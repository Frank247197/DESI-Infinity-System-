import argparse
from .config import Settings
from .registry import ResourceRegistry
from .analytics import inventory_summary
from .search import search_records

def build_parser():
    parser = argparse.ArgumentParser(prog="desi-resources",
        description="DESI∞ governed scientific resource catalogue")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="Create the local catalogue")
    sub.add_parser("list", help="List registered resources")
    search = sub.add_parser("search", help="Search resource metadata")
    search.add_argument("query")
    sub.add_parser("summary", help="Show inventory statistics")
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    registry = ResourceRegistry(Settings().manifest_path)
    if args.command == "init":
        print(f"Catalogue ready: {registry.path}")
    elif args.command == "list":
        for item in registry.list():
            print(f"{item.resource_id}\t{item.status}\t{item.title}")
    elif args.command == "search":
        for item in search_records(registry.list(), args.query):
            print(f"{item.resource_id}\t{item.title}")
    elif args.command == "summary":
        print(inventory_summary(registry.list()))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
