from embermuse.cli import build_parser


def test_builds_parser_with_known_commands() -> None:
    parser = build_parser()
    subcommands = {name for name in parser._actions[1].choices}
    assert "log" in subcommands
    assert "plan" in subcommands
    assert "status" in subcommands
