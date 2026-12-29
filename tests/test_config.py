from pathlib import Path

import pytest

from lunchbot.config import DEFAULT_DATA_DIR, Config, ConfigError


def test_defaults_without_env():
    assert Config.from_env({}) == Config(data_dir=DEFAULT_DATA_DIR)
    assert DEFAULT_DATA_DIR.name == "data"
    assert (DEFAULT_DATA_DIR / "restaurants.txt").exists()


def test_reads_env():
    assert Config.from_env({"LUNCHBOT_DATA_DIR": "/srv/lunchbot"}).data_dir == Path("/srv/lunchbot")


def test_empty_value_falls_back_to_default():
    assert Config.from_env({"LUNCHBOT_DATA_DIR": ""}) == Config.from_env({})


def test_avoid_last_picks_defaults_to_one():
    assert Config.from_env({}).avoid_last_picks == 1


def test_reads_avoid_last_picks_from_env():
    assert Config.from_env({"LUNCHBOT_AVOID_LAST_PICKS": "3"}).avoid_last_picks == 3


def test_avoid_last_picks_can_be_zero():
    assert Config.from_env({"LUNCHBOT_AVOID_LAST_PICKS": "0"}).avoid_last_picks == 0


@pytest.mark.parametrize("value", ["-1", "nope", "1.5"])
def test_invalid_avoid_last_picks_is_rejected(value):
    with pytest.raises(ConfigError):
        Config.from_env({"LUNCHBOT_AVOID_LAST_PICKS": value})
