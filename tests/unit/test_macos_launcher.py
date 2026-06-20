import os
import unittest
from pathlib import Path


class MacOSLauncherTest(unittest.TestCase):
    def test_command_launcher_opens_terminal_friendly_startup(self):
        launcher = Path("启动抖店智能体.command")

        self.assertTrue(launcher.exists())
        self.assertTrue(os.access(launcher, os.X_OK))

        content = launcher.read_text()
        self.assertIn("#!/bin/zsh", content)
        self.assertIn('export PORT="${PORT:-8010}"', content)
        self.assertIn('export AUTO_PORT="${AUTO_PORT:-1}"', content)
        self.assertIn('"$ROOT_DIR/start.sh"', content)
        self.assertIn("浏览器打开", content)
        self.assertIn("按任意键关闭", content)


if __name__ == "__main__":
    unittest.main()
