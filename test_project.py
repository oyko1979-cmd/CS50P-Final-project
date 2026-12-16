import project
from unittest.mock import Mock


def test_get_charname(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Shadowcat")

    assert project.get_charname() == "Shadowcat"


def test_get_value(monkeypatch):
    inputs = iter(["544", "3", "50"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.get_value() == (544, "3", "50")


def test_change_player_stats(monkeypatch):
    fake_connection = Mock()
    fake_cursor = Mock()

    fake_connection.cursor.return_value = fake_cursor

    monkeypatch.setattr(project, "get_connection", lambda: fake_connection)

    project.change_player_stats(544, "3", "50")

    fake_cursor.execute.assert_called_once_with(
        "UPDATE kal_db.dbo.Player SET Level = ? WHERE PID = ?",
        50,
        544
    )

    fake_connection.commit.assert_called_once()