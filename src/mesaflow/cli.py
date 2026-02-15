"""Command-line entry points for mesaflow."""

import argparse

from mesaflow.config import load_config


def build_parser():
    parser = argparse.ArgumentParser(prog="mesaflow")
    parser.add_argument("--config-file", default="pipeline.yaml")
    parser.add_argument("--verbose", action="store_true")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    config = load_config({"name": args.config_file})
    if args.verbose:
        print(f"running pipeline {config.name}")
    return 0
