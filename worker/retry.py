RETRY_TIMEOUT_SECONDS = 5


def should_retry(attempt: int) -> bool:
    return attempt < 3
