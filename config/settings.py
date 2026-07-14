from pathlib import Path

PROJECT_NAME = "JARVIS"

VERSION = "0.0.1"

ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"

MEMORY_DIR = DATA_DIR / "memory"

LOG_DIR = DATA_DIR / "logs"

DEVICE_DIR = DATA_DIR / "devices"