import argparse
from rng import generator


def main():
    parser = argparse.ArgumentParser(
        description="Random Number Generator"
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Seed for reproducible results"
    )

    sub = parser.add_subparsers(
        dest="command",
        required=True
    )

    p_int = sub.add_parser("int", help="Random integer")
    p_int.add_argument("--min", type=int, required=True)
    p_int.add_argument("--max", type=int, required=True)

    p_float = sub.add_parser("float", help="Random float")
    p_float.add_argument("--min", type=float, required=True)
    p_float.add_argument("--max", type=float, required=True)
    p_float.add_argument("--precision", type=int, default=2)

    p_list = sub.add_parser("list", help="List of random integers")
    p_list.add_argument("--min", type=int, required=True)
    p_list.add_argument("--max", type=int, required=True)
    p_list.add_argument("--count", type=int, required=True)
    p_list.add_argument("--unique", action="store_true")

    p_choice = sub.add_parser("choice", help="Random choice from items")
    p_choice.add_argument("--items", nargs="+", required=True)

    p_string = sub.add_parser("string", help="Random string")
    p_string.add_argument("--length", type=int, required=True)

    args = parser.parse_args()

    if args.command == "int":
        print(
            generator.random_int(
                args.min,
                args.max,
                args.seed
            )
        )

    elif args.command == "float":
        print(
            generator.random_float(
                args.min,
                args.max,
                args.precision,
                args.seed
            )
        )

    elif args.command == "list":
        print(
            generator.random_list(
                args.min,
                args.max,
                args.count,
                args.unique,
                args.seed
            )
        )

    elif args.command == "choice":
        print(
            generator.random_choice(
                args.items,
                args.seed
            )
        )

    elif args.command == "string":
        print(
            generator.random_string(
                args.length,
                args.seed
            )
        )


if __name__ == "__main__":
    main()