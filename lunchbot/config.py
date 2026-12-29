"""Runtime configuration, read from environment variables.

See `.env.example` for every setting. Secrets (tokens, signing secrets) must
only ever come from the environment, never from files in the repo.
"""

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

DEFAULT_DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DEFAULT_AVOID_LAST_PICKS = 1


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Config:
    # Directory holding restaurants.txt, drivers.txt and vetos.txt
    data_dir: Path = DEFAULT_DATA_DIR
    # How many of the most recent picks to skip when picking; 0 disables it
    avoid_last_picks: int = DEFAULT_AVOID_LAST_PICKS

    @classmethod
    def from_env(cls, environ: Mapping[str, str] = os.environ) -> "Config":
        data_dir = environ.get("LUNCHBOT_DATA_DIR")
        return cls(
            data_dir=Path(data_dir) if data_dir else DEFAULT_DATA_DIR,
            avoid_last_picks=_avoid_last_picks_from_env(environ),
        )


def _avoid_last_picks_from_env(environ: Mapping[str, str]) -> int:
    raw = environ.get("LUNCHBOT_AVOID_LAST_PICKS", "")
    if not raw:
        return DEFAULT_AVOID_LAST_PICKS
    try:
        value = int(raw)
    except ValueError as e:
        raise ConfigError(
            f"LUNCHBOT_AVOID_LAST_PICKS must be a non-negative integer, got {raw!r}"
        ) from e
    if value < 0:
        raise ConfigError(f"LUNCHBOT_AVOID_LAST_PICKS must be a non-negative integer, got {raw!r}")
    return value
