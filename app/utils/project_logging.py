import logging
import os

import structlog


def setup_logging():
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
    structlog.configure(
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        processors=[
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer(),
        ],
    )
