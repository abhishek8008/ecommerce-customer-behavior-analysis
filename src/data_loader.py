"""
Data loading utilities
"""

import pandas as pd
from pathlib import Path
from typing import Optional
from src.config import RAW_DATA_DIR, PROCESSED_DATA_DIR


def load_raw_data(filename: str, **kwargs) -> pd.DataFrame:
    """
    Load raw data from the raw data directory.
    
    Parameters:
    -----------
    filename : str
        Name of the file to load
    **kwargs : dict
        Additional arguments to pass to pd.read_csv()
    
    Returns:
    --------
    pd.DataFrame
        Loaded dataframe
    """
    filepath = RAW_DATA_DIR / filename
    
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    
    print(f"Loading data from {filepath}")
    
    if filename.endswith('.csv'):
        df = pd.read_csv(filepath, **kwargs)
    elif filename.endswith(('.xls', '.xlsx')):
        df = pd.read_excel(filepath, **kwargs)
    elif filename.endswith('.json'):
        df = pd.read_json(filepath, **kwargs)
    else:
        raise ValueError(f"Unsupported file format: {filename}")
    
    print(f"Loaded {len(df):,} rows and {len(df.columns)} columns")
    return df


def save_processed_data(df: pd.DataFrame, filename: str, **kwargs) -> None:
    """
    Save processed data to the processed data directory.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataframe to save
    filename : str
        Name of the file to save
    **kwargs : dict
        Additional arguments to pass to save function
    """
    filepath = PROCESSED_DATA_DIR / filename
    
    if filename.endswith('.csv'):
        df.to_csv(filepath, index=False, **kwargs)
    elif filename.endswith(('.xls', '.xlsx')):
        df.to_excel(filepath, index=False, **kwargs)
    elif filename.endswith('.parquet'):
        df.to_parquet(filepath, index=False, **kwargs)
    else:
        raise ValueError(f"Unsupported file format: {filename}")
    
    print(f"Saved {len(df):,} rows to {filepath}")


def load_processed_data(filename: str, **kwargs) -> pd.DataFrame:
    """
    Load processed data from the processed data directory.
    
    Parameters:
    -----------
    filename : str
        Name of the file to load
    **kwargs : dict
        Additional arguments to pass to load function
    
    Returns:
    --------
    pd.DataFrame
        Loaded dataframe
    """
    filepath = PROCESSED_DATA_DIR / filename
    
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    
    if filename.endswith('.csv'):
        df = pd.read_csv(filepath, **kwargs)
    elif filename.endswith(('.xls', '.xlsx')):
        df = pd.read_excel(filepath, **kwargs)
    elif filename.endswith('.parquet'):
        df = pd.read_parquet(filepath, **kwargs)
    else:
        raise ValueError(f"Unsupported file format: {filename}")
    
    return df
