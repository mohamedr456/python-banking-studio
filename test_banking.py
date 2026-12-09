import unittest
from datetime import datetime
from unittest.mock import patch
from banking import login, parse_amount, transact, change_password, main


class BankingTests(unittest.TestCase):
    def setUp(self):
        self.account = ["1234", 1000]
        self.transactions = []

    def test_amount_valid(self):
        for raw, expected in [("1", 1), ("0005", 5), ("9" * 100, int("9" * 100))]:
            with self.subTest(raw=raw):
                self.assertEqual(parse_amount(raw), expected)

    def test_amount_invalid(self):
        for raw in ["", "0", "000", "-1", "+1", "1.5", "1e2", "abc", " 5", "5 ", "١٢", "²", "9" * 101]:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_amount(raw)

    def test_deposit(self):
        item = transact(self.account, self.transactions, "Deposit", "250")
        self.assertEqual(self.account[1], 1250)
        self.assertEqual(self.transactions, [item])
        self.assertEqual((item["type"], item["amount"], item["balance"]), ("Deposit", 250, 1250))

    def test_exact_balance_withdrawal(self):
        transact(self.account, self.transactions, "Withdrawal", "1000")
        self.assertEqual(self.account[1], 0)
        self.assertEqual(len(self.transactions), 1)

    def test_invalid_transactions_atomic(self):
        for kind, amount in [("Withdrawal", "1001"), ("Deposit", "0"), ("Withdrawal", "abc"), ("Unknown", "1")]:
            with self.subTest(kind=kind, amount=amount):
                with self.assertRaises(ValueError):
                    transact(self.account, self.transactions, kind, amount)
                self.assertEqual(self.account, ["1234", 1000])
                self.assertEqual(self.transactions, [])

    def test_timestamps_and_running_balance(self):
        a = transact(self.account, self.transactions, "Deposit", "250")
        b = transact(self.account, self.transactions, "Withdrawal", "200")
        self.assertEqual([a["balance"], b["balance"]], [1250, 1050])
        for item in (a, b):
            self.assertIsNotNone(datetime.fromisoformat(item["time"]).utcoffset())
        self.assertLessEqual(datetime.fromisoformat(a["time"]), datetime.fromisoformat(b["time"]))

    @patch("builtins.print")
    def test_login_third_try(self, _):
        with patch("builtins.input", side_effect=["wrong", "wrong", "1234"]):
            self.assertTrue(login(self.account))

    @patch("builtins.print")
    def test_login_lockout(self, _):
        with patch("builtins.input", side_effect=["x", "y", "z"]) as read:
            self.assertFalse(login(self.account))
            self.assertEqual(read.call_count, 3)

    def test_password_validation(self):
        for old, new in [("bad", "5678"), ("1234", ""), ("1234", "1234")]:
            with self.subTest(old=old, new=new):
                with self.assertRaises(ValueError):
                    change_password(self.account, old, new)
                self.assertEqual(self.account, ["1234", 1000])
        change_password(self.account, "1234", "5678")
        self.assertEqual(self.account, ["5678", 1000])

    @patch("builtins.print")
    def test_relogin_preserves_balance_and_history(self, _):
        answers = ["1234", "2", "250", "4", "1234", "5678", "1234", "5678", "3", "200", "1", "5"]
        with patch("builtins.input", side_effect=answers):
            account, history = main()
        self.assertEqual(account, ["5678", 1050])
        self.assertEqual([x["type"] for x in history], ["Deposit", "Withdrawal"])

    @patch("builtins.print")
    def test_relogin_lockout(self, _):
        with patch("builtins.input", side_effect=["1234", "4", "1234", "5678", "1234", "x", "y"]):
            account, history = main()
        self.assertEqual(account, ["5678", 1000])
        self.assertEqual(history, [])

    @patch("builtins.print")
    def test_invalid_operations_and_exit(self, _):
        with patch("builtins.input", side_effect=["1234", "9", "2", "0", "3", "1001", "4", "bad", "5"]) as read:
            account, history = main()
        self.assertEqual(account, ["1234", 1000])
        self.assertEqual(history, [])
        self.assertEqual(read.call_count, 9)


if __name__ == "__main__":
    unittest.main()
