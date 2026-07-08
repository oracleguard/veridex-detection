import structlog

logger = structlog.get_logger()

def log_info(msg: str, **kwargs):
    logger.info(msg, **kwargs)

def log_error(msg: str, **kwargs):
    logger.error(msg, **kwargs)
