"""
Configuration settings for the project
"""

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Output directories
OUTPUT_DIR = PROJECT_ROOT / "outputs"
FIGURES_DIR = OUTPUT_DIR / "figures"
REPORTS_DIR = OUTPUT_DIR / "reports"
MODELS_DIR = OUTPUT_DIR / "models"

# Create directories if they don't exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, FIGURES_DIR, REPORTS_DIR, MODELS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Data file names (update with your actual file names)
CUSTOMERS_FILE = "customers.csv"
TRANSACTIONS_FILE = "transactions.csv"
PRODUCTS_FILE = "products.csv"

# Analysis parameters
RANDOM_STATE = 42
TEST_SIZE = 0.2

# Visualization settings
FIGURE_SIZE = (12, 6)
DPI = 300
STYLE = "seaborn-v0_8"
