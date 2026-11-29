"""Read-only JSON Schema validation; not a quality gate or tool executor."""
import argparse
import json
import math
from pathlib import Path
import sys

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
KINDS = ("project", "state", "evidence")


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in result:
            raise ValueError("duplicate or non-string key")
        result[key] = value
    return result


class StrictLoader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        if self.check_event(yaml.AliasEvent):
            raise ValueError("YAML aliases are not supported")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        return unique_pairs(self.construct_pairs(node, deep=deep))


def reject_constant(value):
    raise ValueError("non-finite JSON number")


def check_json_value(value):
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float) and math.isfinite(value):
        return
    if isinstance(value, list):
        for item in value:
            check_json_value(item)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError("non-string key")
            check_json_value(item)
        return
    raise ValueError("value is not a finite JSON data type")


def load_data(kind, path):
    text = Path(path).read_text(encoding="utf-8")
    if kind == "project":
        value = yaml.load(text, Loader=StrictLoader)
    else:
        value = json.loads(text, object_pairs_hook=unique_pairs,
                           parse_constant=reject_constant)
    check_json_value(value)
    return value


def validator(kind):
    if kind not in KINDS:
        raise ValueError("unknown contract kind")
    schema = json.loads((ROOT / "schemas" / (kind + ".schema.json")).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def errors(kind, value):
    check_json_value(value)
    return sorted(validator(kind).iter_errors(value), key=lambda e: (e.json_path, e.validator))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=KINDS)
    parser.add_argument("file", type=Path)
    args = parser.parse_args(argv)
    try:
        failures = errors(args.kind, load_data(args.kind, args.file))
    except (OSError, ValueError, TypeError, RecursionError, yaml.YAMLError) as exc:
        print(f"INVALID: {type(exc).__name__} (parse/read error)", file=sys.stderr)
        return 2
    if failures:
        for error in failures:
            # Avoid echoing potentially sensitive field values.
            print(f"INVALID: {error.json_path}: {error.validator}", file=sys.stderr)
        return 1
    print("VALID: structure only; not execution readiness or gate approval")
    return 0


if __name__ == "__main__":
    sys.exit(main())
