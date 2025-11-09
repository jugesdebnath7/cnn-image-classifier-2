# === logger.py ===
import os
import logging
import atexit
from logging.handlers import RotatingFileHandler
from pathlib import Path


class AppLogger:
    def __init__(
            self,
            name: str,
            log_dir: str = "artifacts/logs",
            log_file: str = "app.log",
            level: int = logging.INFO,
            max_bytes: int = 10 * 1024 * 1024,
            backup_count: int = 5,
            console_output: bool = True,          
    ) -> None:
        """
        Initialize the logger.
        Args: 
            name: Logger name. 
            log_dir: Directory to store log files. 
            log_file: Log file name. 
            level: Logging level. 
            max_bytes: Max size of each log file before rotation.
            backup_count: Number of rotated log files to keep. 
            console_output: Whether to also log to console.
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)

        # Ensure log directory exists
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        file_path = os.path.join(log_dir, log_file)

        # Add file handler if not already added
        if not any(isinstance(h, RotatingFileHandler) for h in self.logger.handlers):
            file_handler = RotatingFileHandler(
                filename=file_path,
                maxBytes=max_bytes,
                backupCount=backup_count,
                encoding="utf-8",
            )
            file_handler.setFormatter(self._get_formatter())
            self.logger.addHandler(file_handler)

        # Optional console handler
        if console_output and not any(isinstance(h, logging.StreamHandler) for h in self.logger.handlers):
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(self._get_formatter())
            self.logger.addHandler(console_handler)

        # Ensure cleanup on exit
        atexit.register(self.close_handlers)

    @staticmethod
    def _get_formatter() -> logging.Formatter:
        fmt = "%(asctime)s | %(levelname)-8s | %(name)s | %(filename)s:%(lineno)d | %(message)s"
        datefmt = "%Y-%m-%d %H:%M:%S"
        return logging.Formatter(fmt=fmt, datefmt=datefmt)

    def close_handlers(self) -> None:
        for handler in self.logger.handlers[:]:
            handler.close()
            self.logger.removeHandler(handler)

    def get_logger(self) -> logging.Logger:
        return self.logger


