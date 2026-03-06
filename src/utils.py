"""
Utility functions
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any
import json


def get_data_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Get comprehensive summary of a dataframe
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    
    Returns:
    --------
    dict
        Summary statistics
    """
    summary = {
        'shape': df.shape,
        'columns': df.columns.tolist(),
        'dtypes': df.dtypes.to_dict(),
        'missing_values': df.isnull().sum().to_dict(),
        'missing_percentage': (df.isnull().sum() / len(df) * 100).to_dict(),
        'duplicates': df.duplicated().sum(),
        'memory_usage': df.memory_usage(deep=True).sum() / 1024**2  # MB
    }
    
    return summary


def print_data_summary(df: pd.DataFrame) -> None:
    """Print formatted data summary"""
    summary = get_data_summary(df)
    
    print("=" * 60)
    print("DATA SUMMARY")
    print("=" * 60)
    print(f"Shape: {summary['shape'][0]:,} rows × {summary['shape'][1]} columns")
    print(f"Memory Usage: {summary['memory_usage']:.2f} MB")
    print(f"Duplicates: {summary['duplicates']:,}")
    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)
    
    missing_df = pd.DataFrame({
        'Missing Count': summary['missing_values'],
        'Missing %': summary['missing_percentage']
    })
    missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
    
    if len(missing_df) > 0:
        print(missing_df)
    else:
        print("No missing values found!")
    
    print("\n" + "=" * 60)
    print("DATA TYPES")
    print("=" * 60)
    dtype_counts = df.dtypes.value_counts()
    for dtype, count in dtype_counts.items():
        print(f"{dtype}: {count} columns")


def create_date_features(df: pd.DataFrame, date_col: str) -> pd.DataFrame:
    """
    Create time-based features from a date column
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    date_col : str
        Name of the date column
    
    Returns:
    --------
    pd.DataFrame
        Dataframe with additional date features
    """
    df_copy = df.copy()
    
    df_copy[f'{date_col}_year'] = df_copy[date_col].dt.year
    df_copy[f'{date_col}_month'] = df_copy[date_col].dt.month
    df_copy[f'{date_col}_day'] = df_copy[date_col].dt.day
    df_copy[f'{date_col}_dayofweek'] = df_copy[date_col].dt.dayofweek
    df_copy[f'{date_col}_quarter'] = df_copy[date_col].dt.quarter
    df_copy[f'{date_col}_is_weekend'] = df_copy[date_col].dt.dayofweek.isin([5, 6]).astype(int)
    df_copy[f'{date_col}_is_month_start'] = df_copy[date_col].dt.is_month_start.astype(int)
    df_copy[f'{date_col}_is_month_end'] = df_copy[date_col].dt.is_month_end.astype(int)
    
    return df_copy


def calculate_percentage_change(df: pd.DataFrame, 
                               value_col: str,
                               group_col: str = None,
                               periods: int = 1) -> pd.DataFrame:
    """
    Calculate percentage change over time
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    value_col : str
        Column to calculate percentage change for
    group_col : str
        Optional grouping column
    periods : int
        Number of periods to shift for comparison
    
    Returns:
    --------
    pd.DataFrame
        Dataframe with percentage change column
    """
    df_copy = df.copy()
    
    if group_col:
        df_copy[f'{value_col}_pct_change'] = df_copy.groupby(group_col)[value_col].pct_change(periods) * 100
    else:
        df_copy[f'{value_col}_pct_change'] = df_copy[value_col].pct_change(periods) * 100
    
    return df_copy


def export_summary_stats(df: pd.DataFrame, filename: str = 'summary_stats.json') -> None:
    """
    Export summary statistics to JSON file
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    filename : str
        Output filename
    """
    from src.config import REPORTS_DIR
    
    summary = get_data_summary(df)
    
    # Convert to JSON-serializable format
    summary_json = {
        'shape': summary['shape'],
        'columns': summary['columns'],
        'dtypes': {k: str(v) for k, v in summary['dtypes'].items()},
        'missing_values': summary['missing_values'],
        'missing_percentage': summary['missing_percentage'],
        'duplicates': int(summary['duplicates']),
        'memory_usage_mb': float(summary['memory_usage'])
    }
    
    filepath = REPORTS_DIR / filename
    with open(filepath, 'w') as f:
        json.dump(summary_json, f, indent=2)
    
    print(f"Summary statistics exported to {filepath}")
