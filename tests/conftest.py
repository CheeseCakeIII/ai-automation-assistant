import sys
from pathlib import Path

# Добавляем корень проекта в sys.path, чтобы работали импорты `from app...`
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))