from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_settings():
    with (ROOT / "config" / "settings.yaml").open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_keywords():
    with (ROOT / "config" / "keywords.yaml").open(encoding="utf-8") as f:
        return yaml.safe_load(f).get("keywords", [])
