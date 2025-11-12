from pathlib import Path
import logging

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def get_data_path() -> Path:
    return PROJECT_ROOT / "data"


def get_raw_data_path() -> Path:
    return get_data_path() / "raw"


def get_reports_path() -> Path:
    path = PROJECT_ROOT / "reports"
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_models_path() -> Path:
    path = PROJECT_ROOT / "models"
    path.mkdir(parents=True, exist_ok=True)
    return path


def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
