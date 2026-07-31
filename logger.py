"""Logging facade used by the preserved Excel services and Flask routes."""
import logging
import sys
from config import LOG_DIR

LOG_DIR.mkdir(parents=True, exist_ok=True)
_formatter = logging.Formatter("%(asctime)s %(levelname)s [%(name)s] %(message)s")
_logger = logging.getLogger("feedback_web")
_logger.setLevel(logging.INFO)
_logger.propagate = False
if not _logger.handlers:
    file_handler = logging.FileHandler(LOG_DIR / "feedback_web.log", encoding="utf-8")
    console_handler = logging.StreamHandler(sys.stdout)
    for handler in (file_handler, console_handler):
        handler.setFormatter(_formatter)
        _logger.addHandler(handler)

info = _logger.info
warning = _logger.warning
error = _logger.error
exception = _logger.exception
