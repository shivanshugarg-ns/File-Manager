import logging
from functools import wraps
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "app.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Calling: {func.__name__} args={args[1:]} kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"Finished: {func.__name__}")
        return result
    return wrapper
