"""
Module: log_handlers
Logging configuration
"""
import logging


def init_logging(app, logger_name):
    """Set up logging for the application"""
    app.logger.propagate = False
    gunicorn_logger = logging.getLogger(logger_name)
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)
