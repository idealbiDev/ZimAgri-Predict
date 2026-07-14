#!/usr/bin/env python3
"""
Script to create the ZimAgriPredict project structure.
"""

from pathlib import Path


def create_project_structure():
    root = Path("ZimAgriPredict")
    
    # Directories
    directories = [
        root,
        root / "src",
        root / "src" / "data_ingestion",
        root / "src" / "models",
        root / "src" / "inference",
        root / "src" / "delivery",
        root / "tests",
        root / "config",
        root / "data",
        root / "data" / "models",
        root / "docs",
    ]
    
    # Create all directories
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {directory}")
    
    # Files (empty)
    files = [
        # Root files
        root / "LICENSE",
        root / "README.md",
        root / "requirements.txt",
        root / ".env.example",
        root / ".gitignore",
        
        # src
        root / "src" / "__init__.py",
        root / "src" / "main.py",
        
        # data_ingestion
        root / "src" / "data_ingestion" / "__init__.py",
        root / "src" / "data_ingestion" / "weather_api.py",
        root / "src" / "data_ingestion" / "soil_data.py",
        root / "src" / "data_ingestion" / "document_processor.py",
        
        # models
        root / "src" / "models" / "__init__.py",
        root / "src" / "models" / "crop_recommender.py",
        root / "src" / "models" / "weather_forecaster.py",
        root / "src" / "models" / "llm_advisor.py",
        
        # inference
        root / "src" / "inference" / "__init__.py",
        root / "src" / "inference" / "prediction_engine.py",
        
        # delivery
        root / "src" / "delivery" / "__init__.py",
        root / "src" / "delivery" / "sms_gateway.py",
        
        # tests
        root / "tests" / "__init__.py",
        root / "tests" / "test_crop_recommender.py",
        root / "tests" / "test_data_ingestion.py",
        
        # config & data
        root / "config" / "config.yaml",
        root / "data" / "sample_farmer_queries.csv",
        
        # docs
        root / "docs" / "API_REFERENCE.md",
        root / "docs" / "ARCHITECTURE.md",
    ]
    
    # Create all files
    for file in files:
        file.touch(exist_ok=True)
        print(f"✓ Created file: {file}")
    
    print("\n🎉 Project structure created successfully!")
    print(f"Root folder: {root.resolve()}")


if __name__ == "__main__":
    create_project_structure()