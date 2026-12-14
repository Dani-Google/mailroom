import unittest
from unittest import mock

from mailroom import notifications


class NotifierTextTest(unittest.TestCase):
    def sent(self, title, text):
        calls = []
        with mock.patch.object(notifications, "TERMINAL_NOTIFIER", ("/bin/true",)), \
                mock.patch.object(notifications.subprocess, "run",
                                  lambda cmd, **kw: calls.append(cmd)):
            notifications.notify({}, title, text)
        return calls[0]

    def test_a_title_starting_with_a_dash_is_not_read_as_an_option(self):
        cmd = self.sent("-open https://example.com", "hello")
        self.assertEqual(cmd[cmd.index("-title") + 1], " -open https://example.com")

    def test_a_message_starting_with_a_dash_is_not_read_as_an_option(self):
        cmd = self.sent("Invitation", "  -message hi")
        self.assertEqual(cmd[cmd.index("-message") + 1], " -message hi")

    def test_a_message_starting_with_a_bracket_is_not_read_as_an_array(self):
        cmd = self.sent("Invitation", "[Alice, Bob] meeting")
        self.assertEqual(cmd[cmd.index("-message") + 1], " (Alice, Bob) meeting")

    def test_ordinary_text_is_unchanged(self):
        cmd = self.sent("Invitation · Alice", "Lunch at noon [room 2]")
        self.assertEqual(cmd[cmd.index("-title") + 1], "Invitation · Alice")
        self.assertEqual(cmd[cmd.index("-message") + 1], "Lunch at noon (room 2)")


if __name__ == "__main__":
    unittest.main()
