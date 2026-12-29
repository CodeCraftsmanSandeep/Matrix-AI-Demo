from matrix_ai.cli import build_parser


def test_cli_defaults_to_sample_docs() -> None:
    args = build_parser().parse_args(["Compare margins"])
    assert args.query == "Compare margins"
    assert str(args.docs) == "Sample-data/Example1"
    assert args.csv is None
