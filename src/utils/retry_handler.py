from tenacity import retry, stop_after_attempt, wait_exponential
from src.utils.logger import logger

def log_retry_attempt(retry_state):
    logger.warning(
        f"Retrying AI generation. Attempt {retry_state.attempt_number}. "
        f"Exception: {retry_state.outcome.exception()}"
    )

# Decorator to apply to Gemini calls
retry_gemini_call = retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    before_sleep=log_retry_attempt,
    reraise=True
)
