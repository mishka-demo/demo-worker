RETRY_TIMEOUT_SECONDS = 30


def should_retry(attempt: int) -> bool:
    return attempt < 3
