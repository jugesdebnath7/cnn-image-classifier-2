import os

# Base directory for project creation
base_dir = "."

# Project structure dictionary
project_structure = {
    "src/cnn_classifier": ["__init__.py"],
    
    "src/cnn_classifier/models": [
        "__init__.py",
        "cnn.py"
    ],

    "src/cnn_classifier/training": [
        "__init__.py",
        "trainer.py",
        "losses.py",
        "metrics.py",
        "utils.py"
    ],

    "src/cnn_classifier/inference": [
        "__init__.py",
        "predictor.py"
    ],

    "src/cnn_classifier/data": [
        "__init__.py",
        "dataset.py",
        "transforms.py"
    ],

    "src/cnn_classifier/config": [
        "__init__.py",
        "default_config.py",
        "config_loader.py"
    ],

    "src/cnn_classifier/logger": [
        "__init__.py",
        "logger.py"
    ],

    "scripts": [
        "train.py",
        "evaluate.py",
        "infer.py"
    ],

    "api": [
        "__init__.py",
        "main.py",
        "routes.py"
    ],

    "cli": [
        "__init__.py",
        "cnn_cli.py"
    ],

    "artifacts/models": [],
    "artifacts/logs": [],

    "data/raw": [],
    "data/processed": [],

    "tests": [
        "__init__.py",
        "test_models.py",
        "test_trainer.py",
        "test_inference.py",
        "test_config_loader.py",
        "test_logger.py",
        "test_transforms.py"
    ],

    "configs": [
        "train_config.yaml",
        "infer_config.yaml"
    ]
}

# Root-level files
root_files = [
    "README.md",
    "requirements.txt",
    ".gitignore",
    "pyproject.toml",
    "Dockerfile",
    "Makefile",
    "LICENSE"
]

def create_project_structure(base_path, structure, root_files):
    """Creates directories and placeholder files based on a nested dictionary."""
    for folder, files in structure.items():
        folder_path = os.path.join(base_path, folder)
        os.makedirs(folder_path, exist_ok=True)
        for file in files:
            file_path = os.path.join(folder_path, file)
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    f.write(f"# === {file} ===\n")  # placeholder content
    for file in root_files:
        file_path = os.path.join(base_path, file)
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                f.write(f"# === {file} ===\n")

if __name__ == "__main__":
    create_project_structure(base_dir, project_structure, root_files)
    print(f"Project structure created at {os.path.abspath(base_dir)}")

"""

    cnn_image_classifier/
├── src/
│   └── cnn_classifier/
│       ├── __init__.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── cnn.py                  # CNN architectures
│       ├── training/
│       │   ├── __init__.py
│       │   ├── trainer.py              # Training loop
│       │   ├── losses.py               # Custom loss functions
│       │   ├── metrics.py              # Accuracy, F1, IoU
│       │   └── utils.py                # Helper functions (seed, schedulers)
│       ├── inference/
│       │   ├── __init__.py
│       │   └── predictor.py            # Load model + preprocessing & run predictions
│       ├── data/
│       │   ├── __init__.py
│       │   ├── dataset.py
│       │   └── transforms.py           # Preprocessing steps (shared)
│       ├── config/
│       │   ├── __init__.py
│       │   ├── default_config.py       # Default hyperparameters
│       │   └── config_loader.py        # YAML loader + validator
│       └── logger/
│           ├── __init__.py
│           └── logger.py               # Centralized logging (training & inference)
│
├── scripts/
│   ├── train.py                        # Orchestrates training
│   ├── evaluate.py                     # Evaluate trained model
│   └── infer.py                        # Run inference
│
├── api/
│   ├── __init__.py
│   ├── main.py                         # FastAPI or Flask entrypoint
│   └── routes.py                       # Endpoints
│
├── cli/
│   ├── __init__.py
│   └── cnn_cli.py                       # Command-line interface
│
|---data/
|   |__raw
|   |__processed
|
├── artifacts/
│   ├── models/                          # Saved weights + optional preprocessing
│   └── logs/ 
|                           # Training & inference logs
│
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_trainer.py
│   ├── test_inference.py
│   ├── test_config_loader.py
│   ├── test_logger.py
│   └── test_transforms.py
│
├── configs/
│   ├── train_config.yaml                # Training hyperparameters + preprocessing
│   └── infer_config.yaml                # Inference parameters + preprocessing reference
│
├── requirements.txt
├── pyproject.toml
├── README.md
├── Dockerfile
├── Makefile
├── .gitignore
└── LICENSE


"""