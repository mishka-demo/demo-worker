import unittest

from worker.jobs import JobQueue


class JobQueueTest(unittest.TestCase):
    def test_jobs_come_out_in_order(self):
        queue = JobQueue()
        queue.push("first")
        queue.push("second")
        self.assertEqual(queue.pop(), "first")
        self.assertEqual(queue.pop(), "second")
        self.assertIsNone(queue.pop())


if __name__ == "__main__":
    unittest.main()
