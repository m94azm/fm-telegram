import contextlib
import io
import unittest

import fm_telegram
import oss_watch


class HelpTests(unittest.TestCase):
    def help_text(self, main):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), self.assertRaises(SystemExit) as raised:
            main(["--help"])
        self.assertEqual(raised.exception.code, 0)
        return " ".join(output.getvalue().split())

    def test_bridge_help_describes_run_and_global_options(self):
        text = self.help_text(fm_telegram.main)
        for description in (
            "poll Telegram and relay messages to the Firstmate inbox",
            "config file (FM_TELEGRAM_CONFIG; default:",
            "Firstmate home (FM_HOME; default: firstmate_home in the config)",
            "state directory (FM_TELEGRAM_STATE_DIR; default:",
        ):
            with self.subTest(description=description):
                self.assertIn(description, text)
        self.assertIn(str(fm_telegram.DEFAULT_CONFIG), text)
        self.assertIn(str(fm_telegram.DEFAULT_STATE), text)

    def test_watcher_help_describes_commands_and_options(self):
        text = self.help_text(oss_watch.main)
        for description in (
            "check: report new GitHub activity",
            "weekly: send the weekly summary",
            "fm-telegram config file (default:",
            "watcher state directory (default:",
        ):
            with self.subTest(description=description):
                self.assertIn(description, text)
        self.assertIn(str(fm_telegram.DEFAULT_CONFIG), text)
        self.assertIn(str(fm_telegram.DEFAULT_STATE), text)


if __name__ == "__main__":
    unittest.main()
