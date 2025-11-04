import os

# use the current directory as the base path
base_dir = "."

# Project structure
project_structure = {
    "config": [
        "config.yaml"
    ],

    "data/raw": [],
    "data/processed": [],

    "notebooks": [
        # exploratory_analysis.ipynb
    ],

    "src/cnn": [
        "__init__.py",
    ],
    
    "src/cnn/data": [
        "__init__.py",
        "dataset.py",
        "transforms.py"
    ],
    
    "src/cnn/models": [
        "__init__.py",
        "model.py",
        "cnn.py",
    ],
    
     "src/cnn/train": [
        "__init__.py",
        "train.py",
        "evaluate.py",
        "predict.py"
    ],
     
    "src/cnn/utils": [
        "__init__.py",
        "utils.py",
        "visualization.py"
    ],
    
    "src/cnn/inference": [
        "__init__.py",
        "inference.py",
        "infer_webcam.py"
    ],
    
    "src/cnn/api": [
        "__init__.py",
        "app.py",
        "app_main.py",
    ],
    
    "src/cnn/cli": [
        "__init__.py",
        "cli.py",
    ],
    
    "logs": [
        "app.log"
    ],
    
    "checkpoints": [
        "model.pth"
    ],
    
    "tests": [
        "__init__.py",
        "test_dataset.py",
        "test_model.py",
        "test_train.py",
        "test_utils.py",
        "test_inference.py",
        "test_api.py",
        "test_endpoints.py",
        "test_integration.py",
        "test_performance.py",
        "test_security.py",
        "test_load.py",
        "test_save.py",
        "test_config.py",
        "test_logging.py",
        "test_visualization.py",
        "test_transforms.py",
        "test_cnn.py",
        "test_end_to_end.py"
    ],

}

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
    for folder, files in structure.items():
        folder_path = os.path.join(base_path, folder)
        os.makedirs(folder_path, exist_ok=True)
        
        for file in files:
            file_path = os.path.join(folder_path, file)
            with open(file_path, 'w') as f:
                f.write(f"#=== {file} ===\n")  
    
    for file in root_files:
        file_path = os.path.join(base_path, file)
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                f.write(f"#=== {file} ===\n")
                

if __name__ == "__main__":
    create_project_structure(base_dir, project_structure, root_files)
    print(f"Project structure created at {os.path.abspath(base_dir)}")               