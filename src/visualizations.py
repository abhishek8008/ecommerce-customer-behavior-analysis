"""
Visualization utilities
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from typing import Optional, List
from src.config import FIGURES_DIR, FIGURE_SIZE, DPI


def save_figure(fig, filename: str, dpi: int = DPI) -> None:
    """Save matplotlib figure to outputs/figures/"""
    filepath = FIGURES_DIR / filename
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight')
    print(f"Saved figure to {filepath}")


def plot_rfm_distribution(rfm_df: pd.DataFrame, save: bool = True) -> None:
    """
    Plot distribution of RFM metrics
    
    Parameters:
    -----------
    rfm_df : pd.DataFrame
        RFM dataframe
    save : bool
        Whether to save the figure
    """
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    
    # Recency
    axes[0].hist(rfm_df['recency'], bins=30, edgecolor='black')
    axes[0].set_xlabel('Recency (days)')
    axes[0].set_ylabel('Number of Customers')
    axes[0].set_title('Recency Distribution')
    
    # Frequency
    axes[1].hist(rfm_df['frequency'], bins=30, edgecolor='black')
    axes[1].set_xlabel('Frequency')
    axes[1].set_ylabel('Number of Customers')
    axes[1].set_title('Frequency Distribution')
    
    # Monetary
    axes[2].hist(rfm_df['monetary'], bins=30, edgecolor='black')
    axes[2].set_xlabel('Monetary Value')
    axes[2].set_ylabel('Number of Customers')
    axes[2].set_title('Monetary Distribution')
    
    plt.tight_layout()
    
    if save:
        save_figure(fig, 'rfm_distribution.png')
    
    plt.show()


def plot_customer_segments(rfm_df: pd.DataFrame, save: bool = True) -> None:
    """
    Plot customer segments distribution
    
    Parameters:
    -----------
    rfm_df : pd.DataFrame
        RFM dataframe with segments
    save : bool
        Whether to save the figure
    """
    segment_counts = rfm_df['segment'].value_counts()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    segment_counts.plot(kind='bar', ax=ax, edgecolor='black')
    ax.set_xlabel('Customer Segment')
    ax.set_ylabel('Number of Customers')
    ax.set_title('Customer Segmentation')
    ax.tick_params(axis='x', rotation=45)
    
    # Add value labels on bars
    for i, v in enumerate(segment_counts):
        ax.text(i, v + 5, str(v), ha='center', va='bottom')
    
    plt.tight_layout()
    
    if save:
        save_figure(fig, 'customer_segments.png')
    
    plt.show()


def plot_sales_trend(df: pd.DataFrame, 
                     date_col: str = 'date',
                     amount_col: str = 'amount',
                     freq: str = 'D',
                     save: bool = True) -> None:
    """
    Plot sales trend over time
    
    Parameters:
    -----------
    df : pd.DataFrame
        Transaction dataframe
    date_col : str
        Name of date column
    amount_col : str
        Name of amount column
    freq : str
        Frequency for aggregation ('D', 'W', 'M', 'Q', 'Y')
    save : bool
        Whether to save the figure
    """
    daily_sales = df.groupby(pd.Grouper(key=date_col, freq=freq))[amount_col].sum()
    
    fig, ax = plt.subplots(figsize=FIGURE_SIZE)
    daily_sales.plot(ax=ax, linewidth=2)
    ax.set_xlabel('Date')
    ax.set_ylabel('Sales')
    ax.set_title('Sales Trend Over Time')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save:
        save_figure(fig, 'sales_trend.png')
    
    plt.show()


def plot_cohort_analysis(df: pd.DataFrame,
                         customer_col: str = 'customer_id',
                         date_col: str = 'transaction_date',
                         save: bool = True) -> None:
    """
    Create cohort retention heatmap
    
    Parameters:
    -----------
    df : pd.DataFrame
        Transaction dataframe
    customer_col : str
        Name of customer ID column
    date_col : str
        Name of date column
    save : bool
        Whether to save the figure
    """
    # Get first purchase date for each customer
    df['cohort'] = df.groupby(customer_col)[date_col].transform('min')
    df['cohort_period'] = df['cohort'].dt.to_period('M')
    df['transaction_period'] = df[date_col].dt.to_period('M')
    
    # Calculate cohort index
    df['cohort_index'] = (df['transaction_period'] - df['cohort_period']).apply(lambda x: x.n)
    
    # Create cohort table
    cohort_data = df.groupby(['cohort_period', 'cohort_index'])[customer_col].nunique().reset_index()
    cohort_table = cohort_data.pivot(index='cohort_period', columns='cohort_index', values=customer_col)
    
    # Calculate retention rate
    cohort_size = cohort_table.iloc[:, 0]
    retention = cohort_table.divide(cohort_size, axis=0) * 100
    
    # Plot heatmap
    fig, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(retention, annot=True, fmt='.0f', cmap='YlGnBu', ax=ax)
    ax.set_title('Cohort Retention Analysis (%)')
    ax.set_xlabel('Cohort Index (Months)')
    ax.set_ylabel('Cohort Period')
    
    plt.tight_layout()
    
    if save:
        save_figure(fig, 'cohort_analysis.png')
    
    plt.show()


def plot_interactive_sales_funnel(df: pd.DataFrame, 
                                  stages: List[str],
                                  values: List[int],
                                  save: bool = True) -> go.Figure:
    """
    Create interactive sales funnel chart
    
    Parameters:
    -----------
    stages : List[str]
        List of funnel stages
    values : List[int]
        Values for each stage
    save : bool
        Whether to save the figure
    """
    fig = go.Figure(go.Funnel(
        y=stages,
        x=values,
        textinfo="value+percent initial"
    ))
    
    fig.update_layout(
        title='Sales Funnel Analysis',
        height=500
    )
    
    if save:
        fig.write_html(FIGURES_DIR / 'sales_funnel.html')
        print(f"Saved interactive figure to {FIGURES_DIR / 'sales_funnel.html'}")
    
    return fig
