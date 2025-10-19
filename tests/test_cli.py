from python_rpc import add
from python_rpc.cli import main


def test_add():
    assert add(2, 3) == 5


def test_cli_main(capsys):
    res = main(["4", "5"])
    captured = capsys.readouterr()
    assert "9" in captured.out
    assert res == 9
