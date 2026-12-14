"""Shared environment configuration for the application."""
import os
from pathlib import Path

def load_local_env():
    env_file = Path(__file__).with_name('.env')
    if not env_file.exists():
        return
    for raw_line in env_file.read_text(encoding='utf-8').splitlines():
        line = raw_line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('$env:'):
            line = line[5:]
        if '=' not in line:
            continue
        key, value = line.split('=', 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

load_local_env()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite')

# Prefer this application's configured Gemini key over a stale global key.
if GEMINI_API_KEY and os.getenv('GOOGLE_API_KEY'):
    os.environ.pop('GOOGLE_API_KEY', None)
