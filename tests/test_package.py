from importlib.metadata import version

import inquisio
from inquisio.cli import main


def test_version_matches_metadata():
    assert inquisio.__version__ == version("inquisio")


def test_cli_prints_version(capsys):
    main()
    assert inquisio.__version__ in capsys.readouterr().out
