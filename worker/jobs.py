from collections import deque


class JobQueue:
    def __init__(self):
        self._jobs = deque()

    def __len__(self):
        return len(self._jobs)

    def push(self, job):
        self._jobs.append(job)

    def pop(self):
        return self._jobs.popleft() if self._jobs else None
