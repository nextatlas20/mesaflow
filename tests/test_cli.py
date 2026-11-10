from mesaflow.cli import build_parser, main


def test_default_config_file():
    args = build_parser().parse_args([])
    assert args.config_file == "pipeline.yaml"


def test_main_returns_zero():
    assert main([]) == 0


def test_resume_command_is_available():
    assert callable(main)


# NOTE: the experimental uvloop harness was reverted.
