import unittest

from worker.retry import RETRY_TIMEOUT_SECONDS, should_retry


class RetryTest(unittest.TestCase):
    def test_gives_up_after_three_attempts(self):
        self.assertTrue(should_retry(2))
        self.assertFalse(should_retry(3))

    def test_waits_a_while_before_retrying(self):
        self.assertGreater(RETRY_TIMEOUT_SECONDS, 0)


if __name__ == "__main__":
    unittest.main()
