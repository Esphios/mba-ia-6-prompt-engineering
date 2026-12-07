"""Offline tests against the real helpers; remote SDK boundary is mocked."""
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from shared.datasets import upload_langsmith_dataset, upload_langfuse_dataset


class NotFoundError(Exception):
    pass


class DatasetTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "dataset.jsonl"
        self.good = {"inputs": {"code": "ação"}, "outputs": {"findings": []}, "metadata": {"topic": "test"}}
        self.path.write_text(json.dumps(self.good, ensure_ascii=False) + "\n", encoding="utf-8")
        self.smith = Mock()
        self.smith.has_dataset.return_value = False
        self.fuse = Mock()
        self.fuse.api.datasets.get.side_effect = NotFoundError
        module = types.ModuleType("langfuse.api.resources.commons.errors.not_found_error")
        module.NotFoundError = NotFoundError
        patcher = patch.dict(sys.modules, {module.__name__: module})
        patcher.start()
        self.addCleanup(patcher.stop)

    def upload(self, client):
        fn = upload_langsmith_dataset if client is self.smith else upload_langfuse_dataset
        return fn(self.path, "course", "desc", client)

    def invalid(self, data):
        self.path.write_text(data, encoding="utf-8")
        for client in (self.smith, self.fuse):
            with self.subTest(client="smith" if client is self.smith else "fuse"):
                with self.assertRaises(ValueError):
                    self.upload(client)
                self.assertEqual(client.mock_calls, [])

    def test_empty(self): self.invalid("")
    def test_blank(self): self.invalid("\n")
    def test_bad_json(self): self.invalid("{oops}\n")
    def test_missing_field_late(self): self.invalid(json.dumps(self.good) + '\n{"inputs":{}}\n')
    def test_non_object(self): self.invalid("[]\n")
    def test_wrong_inputs(self): self.invalid('{"inputs":[],"outputs":{}}\n')
    def test_wrong_outputs(self): self.invalid('{"inputs":{},"outputs":null}\n')
    def test_wrong_metadata(self): self.invalid('{"inputs":{},"outputs":{},"metadata":[]}\n')
    def test_extra_field(self): self.invalid('{"inputs":{},"outputs":{},"extra":1}\n')
    def test_nan(self): self.invalid('{"inputs":{"x":NaN},"outputs":{}}\n')
    def test_overflow(self): self.invalid('{"inputs":{"x":1e999},"outputs":{}}\n')
    def test_duplicate(self): self.invalid('{"inputs":{"x":1,"x":2},"outputs":{}}\n')
    def test_smith_success(self):
        self.assertEqual(self.upload(self.smith), 1)
        self.smith.create_example.assert_called_once_with(inputs=self.good["inputs"], outputs=self.good["outputs"], metadata=self.good["metadata"], dataset_id=self.smith.create_dataset.return_value.id)
        self.smith.delete_example.assert_not_called()
    def test_fuse_success(self):
        self.assertEqual(self.upload(self.fuse), 1)
        self.fuse.create_dataset_item.assert_called_once_with(dataset_name="course", input=self.good["inputs"], expected_output=self.good["outputs"], metadata=self.good["metadata"])
        self.fuse.flush.assert_called_once()
    def test_smith_exists(self):
        self.smith.has_dataset.return_value = True
        with self.assertRaises(ValueError): self.upload(self.smith)
        self.smith.create_dataset.assert_not_called()
        self.smith.delete_example.assert_not_called()
    def test_fuse_exists(self):
        self.fuse.api.datasets.get.side_effect = None
        with self.assertRaises(ValueError): self.upload(self.fuse)
        self.fuse.create_dataset.assert_not_called()
        self.fuse.create_dataset_item.assert_not_called()
    def test_smith_lookup_error(self):
        self.smith.has_dataset.side_effect = PermissionError
        with self.assertRaises(PermissionError): self.upload(self.smith)
        self.smith.create_dataset.assert_not_called()
    def test_fuse_lookup_error(self):
        self.fuse.api.datasets.get.side_effect = PermissionError
        with self.assertRaises(PermissionError): self.upload(self.fuse)
        self.fuse.create_dataset.assert_not_called()
    def test_create_failure(self):
        for client in (self.smith, self.fuse):
            client.create_dataset.side_effect = TimeoutError
            with self.assertRaises(TimeoutError): self.upload(client)
            client.create_example.assert_not_called()
            client.create_dataset_item.assert_not_called()
    def test_item_failure(self):
        self.smith.create_example.side_effect = TimeoutError
        self.fuse.create_dataset_item.side_effect = TimeoutError
        for client in (self.smith, self.fuse):
            with self.assertRaises(TimeoutError): self.upload(client)
            client.delete_example.assert_not_called()
            client.delete_dataset.assert_not_called()
            client.create_dataset.assert_called_once()
        self.fuse.flush.assert_not_called()
    def test_fuse_flush_error(self):
        self.fuse.flush.side_effect = TimeoutError
        with self.assertRaises(TimeoutError): self.upload(self.fuse)
    def test_fuse_invalid_metadata(self):
        with self.assertRaises(ValueError):
            upload_langfuse_dataset(self.path, "course", "desc", self.fuse, [])
        self.assertEqual(self.fuse.mock_calls, [])


if __name__ == "__main__":
    unittest.main()
