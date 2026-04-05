import time
import functools
import logging

logger = logging.getLogger(__name__)

def retry(max_attempts=3, delay_seconds=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        logger.error(f"Failed after {max_attempts} attempts: {e}")
                        raise e
                    logger.warning(f"Attempt {attempt} failed: {e}. Retrying in {delay_seconds}s...")
                    time.sleep(delay_seconds)
        return wrapper
    return decorator