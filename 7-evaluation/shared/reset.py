"""Explicit, ID-bound dataset deletion. Never deletes prompts."""
import argparse
from uuid import UUID


def run_reset(dataset_name: str) -> None:
    parser = argparse.ArgumentParser(description=f"Reset dataset {dataset_name}; dry-run by default")
    parser.add_argument('--execute', action='store_true', help='Authorize deletion of the specified dataset')
    parser.add_argument('--confirm-dataset', help='Exact dataset name')
    parser.add_argument('--expected-id', type=UUID, help='Dataset UUID verified in the intended account')
    args = parser.parse_args()
    if not args.execute:
        print(f'Dry run: {dataset_name}; no remote operations. Verify account, backup and UUID before deletion.')
        return
    if args.confirm_dataset != dataset_name or args.expected_id is None:
        parser.error('--execute requires matching --confirm-dataset and --expected-id')

    # Import credentials and create the SDK client only after authorization.
    from dotenv import load_dotenv
    from langsmith import Client
    load_dotenv()
    client = Client()
    dataset = client.read_dataset(dataset_name=dataset_name)
    if dataset.name != dataset_name or UUID(str(dataset.id)) != args.expected_id:
        raise ValueError('Dataset identity differs from confirmation; no deletion performed')
    client.delete_dataset(dataset_id=args.expected_id)
    print(f'Deleted dataset {dataset_name} ({args.expected_id})')
