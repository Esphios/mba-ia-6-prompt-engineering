"""Create-only upload of validated course datasets; no automatic replacement."""
import json
from pathlib import Path
from typing import Optional


def _reject_constant(value):
    raise ValueError(f"Non-standard JSON constant: {value}")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load_dataset(dataset_file: Path) -> list[dict]:
    """Validate the entire UTF-8 JSONL file before any remote operation."""
    records = []
    with dataset_file.open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            try:
                row = json.loads(line, parse_constant=_reject_constant,
                                 object_pairs_hook=_unique_object)
                if not isinstance(row, dict) or not {"inputs", "outputs"} <= row.keys():
                    raise ValueError("Expected an object with inputs and outputs")
                if row.keys() - {"inputs", "outputs", "metadata"}:
                    raise ValueError("Unknown record fields")
                if not all(isinstance(row[key], dict) for key in ("inputs", "outputs")):
                    raise ValueError("inputs and outputs must be objects")
                if not isinstance(row.get("metadata", {}), dict):
                    raise ValueError("metadata must be an object")
                # Reject overflow to infinity and ensure re-serialization is possible.
                json.dumps(row, allow_nan=False, ensure_ascii=False).encode("utf-8")
            except (ValueError, RecursionError) as exc:
                raise ValueError(f"Invalid dataset record at line {number}") from exc
            records.append(row)
    if not records:
        raise ValueError("Dataset must contain at least one record")
    return records


def upload_langsmith_dataset(dataset_file: Path, dataset_name: str,
                             description: str, langsmith_client) -> int:
    """Create a new dataset. Existing-name or transport errors propagate."""
    records = load_dataset(dataset_file)
    if langsmith_client.has_dataset(dataset_name=dataset_name):
        raise ValueError("Dataset already exists; choose a new name")
    dataset = langsmith_client.create_dataset(dataset_name=dataset_name,
                                             description=description)
    for row in records:
        langsmith_client.create_example(inputs=row["inputs"], outputs=row["outputs"],
                                        metadata=row.get("metadata", {}), dataset_id=dataset.id)
    return len(records)


def upload_langfuse_dataset(dataset_file: Path, dataset_name: str,
                            description: str, langfuse_client,
                            metadata_override: Optional[dict] = None) -> int:
    """Create a new dataset; only a typed lookup 404 permits creation."""
    records = load_dataset(dataset_file)
    if metadata_override is not None:
        if not isinstance(metadata_override, dict):
            raise ValueError("Dataset metadata must be an object")
        json.dumps(metadata_override, allow_nan=False, ensure_ascii=False).encode("utf-8")
    from langfuse.api.resources.commons.errors.not_found_error import NotFoundError

    try:
        langfuse_client.api.datasets.get(dataset_name=dataset_name)
    except NotFoundError:
        pass
    else:
        raise ValueError("Dataset already exists; choose a new name")
    langfuse_client.create_dataset(name=dataset_name, description=description,
                                  metadata=metadata_override if metadata_override is not None else {"source": "upload_script"})
    for row in records:
        langfuse_client.create_dataset_item(dataset_name=dataset_name, input=row["inputs"],
                                            expected_output=row["outputs"], metadata=row.get("metadata", {}))
    langfuse_client.flush()
    return len(records)
