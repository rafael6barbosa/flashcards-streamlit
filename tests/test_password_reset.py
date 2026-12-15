import hashlib
import unittest
from unittest.mock import MagicMock, patch

from src import db


class PasswordResetTests(unittest.TestCase):
    def setUp(self):
        self.connection = MagicMock()
        self.connection.__enter__.return_value = self.connection
        self.cursor = MagicMock()
        self.connection.cursor.return_value.__enter__.return_value = self.cursor

    @patch("src.db.get_connection")
    def test_reset_token_is_stored_as_a_hash(self, get_connection):
        get_connection.return_value = self.connection
        self.cursor.fetchone.return_value = (17,)

        token = db.create_password_reset_token(" Person@Example.com ")

        self.assertIsNotNone(token)
        calls = self.cursor.execute.call_args_list
        self.assertEqual(calls[0].args[1], ("person@example.com",))
        self.assertEqual(
            calls[2].args[1][0],
            hashlib.sha256(token.encode("utf-8")).hexdigest(),
        )
        self.assertNotEqual(calls[2].args[1][0], token)
        self.assertIn("INTERVAL '30 minutes'", calls[2].args[0])

    @patch("src.db.get_connection")
    def test_valid_reset_changes_password_and_consumes_tokens(self, get_connection):
        get_connection.return_value = self.connection
        self.cursor.fetchone.return_value = (17,)

        self.assertTrue(db.reset_password("one-time-token", "new-password"))

        calls = self.cursor.execute.call_args_list
        stored_password_hash, user_id = calls[1].args[1]
        self.assertEqual(user_id, 17)
        self.assertTrue(db._verify_password("new-password", stored_password_hash))
        self.assertIn("expires_at > CURRENT_TIMESTAMP", calls[0].args[0])
        self.assertIn("FOR UPDATE", calls[0].args[0])
        self.assertIn("DELETE FROM password_reset_tokens", calls[2].args[0])
        self.assertEqual(calls[2].args[1], (17,))
        self.connection.commit.assert_called_once()

    @patch("src.db.get_connection")
    def test_unknown_email_does_not_create_a_token(self, get_connection):
        get_connection.return_value = self.connection
        self.cursor.fetchone.return_value = None

        self.assertIsNone(db.create_password_reset_token("missing@example.com"))

        self.assertEqual(self.cursor.execute.call_count, 1)

    @patch("src.db.get_connection")
    def test_invalid_token_does_not_change_password(self, get_connection):
        get_connection.return_value = self.connection
        self.cursor.fetchone.return_value = None

        self.assertFalse(db.reset_password("expired-or-used-token", "new-password"))

        self.assertEqual(self.cursor.execute.call_count, 1)
        self.connection.commit.assert_not_called()


if __name__ == "__main__":
    unittest.main()
