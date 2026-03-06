"""
Data preprocessing utilities
"""

import pandas as pd
import numpy as np
from typing import List, Optional


class DataPreprocessor:
    """
    Class for preprocessing e-commerce data
    """
    
    def __init__(self):
        self.numeric_cols = []
        self.categorical_cols = []
        self.datetime_cols = []
    
    def identify_column_types(self, df: pd.DataFrame) -> None:
        """Identify and categorize column types"""
        self.numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        self.datetime_cols = df.select_dtypes(include=['datetime64']).columns.tolist()
        
        print(f"Numeric columns: {len(self.numeric_cols)}")
        print(f"Categorical columns: {len(self.categorical_cols)}")
        print(f"Datetime columns: {len(self.datetime_cols)}")
    
    def handle_missing_values(self, df: pd.DataFrame, strategy: dict = None) -> pd.DataFrame:
        """
        Handle missing values based on strategy
        
        Parameters:
        -----------
        df : pd.DataFrame
            Input dataframe
        strategy : dict
            Dictionary mapping column names to strategies ('drop', 'mean', 'median', 'mode', 'ffill', 'bfill')
        """
        df_clean = df.copy()
        
        if strategy is None:
            # Default strategy
            for col in self.numeric_cols:
                df_clean[col].fillna(df_clean[col].median(), inplace=True)
            for col in self.categorical_cols:
                df_clean[col].fillna(df_clean[col].mode()[0] if not df_clean[col].mode().empty else 'Unknown', inplace=True)
        else:
            for col, method in strategy.items():
                if method == 'drop':
                    df_clean.dropna(subset=[col], inplace=True)
                elif method == 'mean':
                    df_clean[col].fillna(df_clean[col].mean(), inplace=True)
                elif method == 'median':
                    df_clean[col].fillna(df_clean[col].median(), inplace=True)
                elif method == 'mode':
                    df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)
                elif method == 'ffill':
                    df_clean[col].fillna(method='ffill', inplace=True)
                elif method == 'bfill':
                    df_clean[col].fillna(method='bfill', inplace=True)
        
        return df_clean
    
    def remove_duplicates(self, df: pd.DataFrame, subset: Optional[List[str]] = None) -> pd.DataFrame:
        """Remove duplicate rows"""
        df_clean = df.copy()
        before = len(df_clean)
        df_clean.drop_duplicates(subset=subset, inplace=True)
        after = len(df_clean)
        print(f"Removed {before - after:,} duplicate rows")
        return df_clean
    
    def convert_datetime(self, df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
        """Convert columns to datetime format"""
        df_clean = df.copy()
        for col in columns:
            df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce')
            print(f"Converted {col} to datetime")
        return df_clean
    
    def remove_outliers(self, df: pd.DataFrame, columns: List[str], method: str = 'iqr', threshold: float = 1.5) -> pd.DataFrame:
        """
        Remove outliers using IQR or Z-score method
        
        Parameters:
        -----------
        df : pd.DataFrame
            Input dataframe
        columns : List[str]
            Columns to check for outliers
        method : str
            'iqr' or 'zscore'
        threshold : float
            Threshold for outlier detection (1.5 for IQR, 3 for Z-score typically)
        """
        df_clean = df.copy()
        
        for col in columns:
            if method == 'iqr':
                Q1 = df_clean[col].quantile(0.25)
                Q3 = df_clean[col].quantile(0.75)
                IQR = Q3 - Q1
                lower = Q1 - threshold * IQR
                upper = Q3 + threshold * IQR
                before = len(df_clean)
                df_clean = df_clean[(df_clean[col] >= lower) & (df_clean[col] <= upper)]
                after = len(df_clean)
                print(f"Removed {before - after:,} outliers from {col} using IQR")
            
            elif method == 'zscore':
                from scipy import stats
                z_scores = np.abs(stats.zscore(df_clean[col]))
                before = len(df_clean)
                df_clean = df_clean[z_scores < threshold]
                after = len(df_clean)
                print(f"Removed {before - after:,} outliers from {col} using Z-score")
        
        return df_clean
