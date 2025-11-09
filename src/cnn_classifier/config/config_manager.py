#===config_manager.py===
from typing import Any, Union, Optional
from pathlib import Path
from cnn_classifier.logger.logger import AppLogger
from cnn_classifier.config.config_loader import YAMLConfig
from cnn_classifier.config.config_validator import (
    AppMetadata,
    DataConfig,
    ImageConfig,
    TrainingConfig,
    AugmentationConfig,
    AppConfig
)


class ConfigManager:
    def __init__(
        self, 
        config_path: str = None, 
        logger: AppLogger | None = None
    ) -> None:
        """
        Initialize ConfigManager by loading and validating the config.
        """
        self.yaml_config = YAMLConfig(config_path, logger)
        self._config = self.yaml_config.get_config()  

    def app_meta_data(self) -> AppMetadata:
        return self._config.app

    def data_config(self) -> DataConfig:
        return self._config.data

    def image_config(self) -> ImageConfig:
        return self._config.image

    def training_config(self) -> TrainingConfig:
        return self._config.training

    def augmentation_config(self) -> AugmentationConfig:
        return self._config.augmentation

    def app_config(self) -> AppConfig:
        return self._config
