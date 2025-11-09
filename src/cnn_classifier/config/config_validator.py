# === config_validator.py ===
from typing import List, Optional, Literal
from pydantic import BaseModel, Field

# === Metadata ===
class AppMetadata(BaseModel):
    name: str
    version: str
    description: str

# === Dataset Splits ===
class SplitConfig(BaseModel):
    train: float
    validation: float
    test: float

# === Data Config ===
class DataConfig(BaseModel):
    root_dir: str
    raw_dir: str
    processed_dir: str
    categories: List[str]
    splits: SplitConfig

# === Image Settings ===
class ImageConfig(BaseModel):
    size: int
    channels: int
    mean: List[float]
    std: List[float]

# === Optimizer and Scheduler ===
class OptimizerConfig(BaseModel):
    type: Literal["Adam", "SGD"]
    weight_decay: float

class SchedulerConfig(BaseModel):
    type: Literal["StepLR", "None"]
    step_size: int
    gamma: float

# === Early Stopping ===
class EarlyStoppingConfig(BaseModel):
    enabled: bool
    patience: Optional[int]

# === Training ===
class TrainingConfig(BaseModel):
    batch_size: int
    num_workers: int
    epochs: int
    learning_rate: float
    optimizer: OptimizerConfig
    scheduler: SchedulerConfig
    early_stopping: EarlyStoppingConfig

# === Augmentation ===
class AugmentationParams(BaseModel):
    horizontal_flip: bool
    rotation: int
    zoom_range: float
    brightness: float

class AugmentationConfig(BaseModel):
    enabled: bool
    params: AugmentationParams

# === Root App Config ===
class AppConfig(BaseModel):
    app: AppMetadata
    data: DataConfig
    image: ImageConfig
    training: TrainingConfig
    augmentation: AugmentationConfig
    seed: int
    device: Literal["cuda", "cpu"]
