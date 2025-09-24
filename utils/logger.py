import logging
import logging.config

def get_logger(name: str):
    logging_config = {
        "version": 1,
        "formatters": {
            "default": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            }
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "default",
                "level": "INFO"
            }
        },
        "root": {
            "handlers": ["console"],
            "level": "INFO"
        }
    }
    logging.config.dictConfig(logging_config)
    return logging.getLogger(name)
