# === config_loader.py ===
import os
import yaml
import logging
from pathlib import Path
from typing import Any
from pydantic import ValidationError
from cnn_classifier.logger.logger import AppLogger
from cnn_classifier.config.config_validator import AppConfig


class YAMLConfig:
    """
    Loads and validates YAML configuration files for the CNN classifier project.
    """
    def __init__(
        self,
        config_path: str | None = None,
        logger: AppLogger | None = None
    ) -> None:
        """
        Initialize YAMLConfig with the path to the config file.
        Loads and validates the config on instantiation.

        Args:
            config_path (str): Path to the YAML configuration file.
            logger (AppLogger): 
        """
        PATH = Path(__file__).parents[3]
        self.config_path = Path(config_path) if config_path \
            else PATH / "configs/train_config.yaml"
        self.logger = logger.get_logger() if logger else logging.getLogger(__name__)
        self.raw_cfg: dict[str, Any] = {}
        self.load_config()
 
    def load_config(self) -> None:
        """
        Load the YAML configuration file into a dictionary.

        Raises:
            FileNotFoundError: If the config file does not exist.
            RuntimeError: If there is an error parsing the YAML file.
        """
        if not self.config_path.exists():
            self.logger.error(f"Config file not found: {self.config_path}")
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        try:
            with self.config_path.open('r', encoding='utf-8') as f:
                self.raw_cfg = yaml.safe_load(f) or {}
                self.logger.info(f"Configuration loaded successfully from {self.config_path}")
        except yaml.YAMLError as e:
            self.logger.error(f"Error in parsing YAML file:{e}")
            raise RuntimeError(f"Error in parsing YAML file:{e}")        
       
    def validate_config(self) -> AppConfig:
        """
        Validate the loaded configuration dictionary against the AppConfig Pydantic model.

        Returns:
            AppConfig: The validated configuration object.

        Raises:
            ValidationError: If the configuration does not conform to the schema.
        """
        try:
            validated_config = AppConfig(**self.raw_cfg)
            self.logger.info("Configuration validation successful.")
            return validated_config
        except ValidationError as e:
            self.logger.error("Configuration validation error.")   
            self.logger.error(str(e))
            raise e 

    def get_config(self) -> AppConfig: 
        if not self.raw_cfg:
            self.load_config()
        return self.validate_config()