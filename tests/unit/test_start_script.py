import os
import unittest
from pathlib import Path


class StartScriptTest(unittest.TestCase):
    def test_start_script_bootstraps_api_server(self):
        script = Path("start.sh")

        self.assertTrue(script.exists())
        content = script.read_text()
        self.assertIn('VENV_DIR="${VENV_DIR:-.venv}"', content)
        self.assertIn('APP_HOST="${APP_HOST:-127.0.0.1}"', content)
        self.assertNotIn('HOST="${HOST:-127.0.0.1}"', content)
        self.assertIn('python3 -m venv "$VENV_DIR"', content)
        self.assertIn("python -m pip install -e '.[api]'", content)
        self.assertIn("uvicorn services.api.main:app", content)
        self.assertIn('RELOAD="${RELOAD:-0}"', content)
        self.assertIn('AUTO_PORT="${AUTO_PORT:-0}"', content)
        self.assertIn('CANDIDATE_PORT=$((CANDIDATE_PORT + 1))', content)
        self.assertTrue(os.access(script, os.X_OK))


if __name__ == "__main__":
    unittest.main()
