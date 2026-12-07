"""Offline tests of the actual CLI entrypoints with a fake SDK."""
import contextlib
import io
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch
from uuid import UUID

ROOT = Path(__file__).resolve().parent
NAMES = {
    '1-basic': 'evaluation_basic_dataset',
    '2-precision': 'evaluation_precision_dataset',
    '3-pairwise': 'pairwise_initial_comparison',
    '4-pairwise-doc': 'dataset_docgen',
}
ID = '00000000-0000-4000-8000-000000000001'
OTHER = '00000000-0000-4000-8000-000000000002'

class ResetTests(unittest.TestCase):
    def run_cli(self, folder, args, *, actual_id=ID, error=None, delete_error=None, module_name='__main__'):
        client = Mock()
        client.read_dataset.return_value = SimpleNamespace(id=UUID(actual_id), name=NAMES[folder])
        client.read_dataset.side_effect = error
        client.delete_dataset.side_effect = delete_error
        sdk = ModuleType('langsmith')
        sdk.Client = Mock(return_value=client)
        dotenv = ModuleType('dotenv')
        dotenv.load_dotenv = Mock()
        out = io.StringIO()
        caught = None
        with patch.dict(sys.modules, {'langsmith': sdk, 'dotenv': dotenv}), patch.object(sys, 'argv', [str(ROOT / folder / 'reset.py'), *args]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                runpy.run_path(str(ROOT / folder / 'reset.py'), run_name=module_name)
            except (SystemExit, Exception) as exc:
                caught = exc
        return sdk, client, dotenv, caught, out.getvalue()

    def confirmed(self, folder):
        return ['--execute', '--confirm-dataset', NAMES[folder], '--expected-id', ID]

    def test_dry_run_every_entrypoint(self):
        for folder in NAMES:
            with self.subTest(folder=folder):
                sdk, client, dotenv, error, output = self.run_cli(folder, [])
                self.assertIsNone(error)
                sdk.Client.assert_not_called()
                dotenv.load_dotenv.assert_not_called()
                self.assertEqual(client.mock_calls, [])
                self.assertIn(NAMES[folder], output)

    def test_import_no_side_effects(self):
        for folder in NAMES:
            with self.subTest(folder=folder):
                sdk, client, dotenv, error, _ = self.run_cli(folder, [], module_name='not_main')
                self.assertIsNone(error)
                sdk.Client.assert_not_called()
                dotenv.load_dotenv.assert_not_called()

    def test_missing_confirmation(self):
        sdk, _, _, error, _ = self.run_cli('1-basic', ['--execute'])
        self.assertIsInstance(error, SystemExit)
        self.assertNotEqual(error.code, 0)
        sdk.Client.assert_not_called()

    def test_wrong_name(self):
        sdk, _, _, error, _ = self.run_cli('1-basic', ['--execute', '--confirm-dataset', 'wrong', '--expected-id', ID])
        self.assertIsInstance(error, SystemExit)
        sdk.Client.assert_not_called()

    def test_invalid_uuid(self):
        sdk, _, _, error, _ = self.run_cli('1-basic', ['--execute', '--confirm-dataset', NAMES['1-basic'], '--expected-id', 'invalid'])
        self.assertIsInstance(error, SystemExit)
        sdk.Client.assert_not_called()

    def test_id_mismatch(self):
        _, client, _, error, _ = self.run_cli('1-basic', self.confirmed('1-basic'), actual_id=OTHER)
        self.assertIsInstance(error, ValueError)
        client.delete_dataset.assert_not_called()

    def test_lookup_failure(self):
        _, client, _, error, _ = self.run_cli('1-basic', self.confirmed('1-basic'), error=PermissionError('forbidden'))
        self.assertIsInstance(error, PermissionError)
        client.delete_dataset.assert_not_called()

    def test_delete_failure(self):
        _, client, _, error, output = self.run_cli('1-basic', self.confirmed('1-basic'), delete_error=TimeoutError('uncertain'))
        self.assertIsInstance(error, TimeoutError)
        client.delete_dataset.assert_called_once_with(dataset_id=UUID(ID))
        self.assertNotIn('Deleted dataset', output)

    def test_exact_id_and_no_prompt_deletion(self):
        for folder in NAMES:
            with self.subTest(folder=folder):
                _, client, _, error, output = self.run_cli(folder, self.confirmed(folder))
                self.assertIsNone(error)
                client.read_dataset.assert_called_once_with(dataset_name=NAMES[folder])
                client.delete_dataset.assert_called_once_with(dataset_id=UUID(ID))
                client.delete_prompt.assert_not_called()
                self.assertIn('Deleted dataset', output)

    def test_confirmation_without_execute_does_not_connect(self):
        sdk, _, _, error, _ = self.run_cli('1-basic', ['--confirm-dataset', NAMES['1-basic'], '--expected-id', ID])
        self.assertIsNone(error)
        sdk.Client.assert_not_called()

if __name__ == '__main__':
    unittest.main()
