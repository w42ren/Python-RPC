"""Simple CLI for python_rpc."""

import argparse
from . import add


def build_parser():
    p = argparse.ArgumentParser(prog="python-rpc")
    p.add_argument("a", type=int)
    p.add_argument("b", type=int)
    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    result = add(args.a, args.b)
    print(result)
    return result


if __name__ == "__main__":
    main()
