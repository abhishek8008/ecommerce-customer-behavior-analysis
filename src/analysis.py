"""
Analysis utilities for customer behavior
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def calculate_rfm(df: pd.DataFrame, 
                  customer_col: str = 'customer_id',
                  date_col: str = 'transaction_date',
                  amount_col: str = 'amount',
                  reference_date: datetime = None) -> pd.DataFrame:
    """
    Calculate RFM (Recency, Frequency, Monetary) metrics for customers
    
    Parameters:
    -----------
    df : pd.DataFrame
        Transaction dataframe
    customer_col : str
        Name of customer ID column
    date_col : str
        Name of transaction date column
    amount_col : str
        Name of amount/revenue column
    reference_date : datetime
        Reference date for recency calculation (default: max date in data)
    
    Returns:
    --------
    pd.DataFrame
        RFM dataframe with scores
    """
    if reference_date is None:
        reference_date = df[date_col].max()
    
    rfm = df.groupby(customer_col).agg({
        date_col: lambda x: (reference_date - x.max()).days,  # Recency
        customer_col: 'count',  # Frequency
        amount_col: 'sum'  # Monetary
    }).rename(columns={
        date_col: 'recency',
        customer_col: 'frequency',
        amount_col: 'monetary'
    })
    
    # Calculate RFM scores (1-5, where 5 is best)
    rfm['r_score'] = pd.qcut(rfm['recency'], q=5, labels=[5, 4, 3, 2, 1], duplicates='drop')
    rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), q=5, labels=[1, 2, 3, 4, 5], duplicates='drop')
    rfm['m_score'] = pd.qcut(rfm['monetary'].rank(method='first'), q=5, labels=[1, 2, 3, 4, 5], duplicates='drop')
    
    # Create RFM segment
    rfm['rfm_score'] = rfm['r_score'].astype(str) + rfm['f_score'].astype(str) + rfm['m_score'].astype(str)
    
    return rfm.reset_index()


def segment_customers(rfm_df: pd.DataFrame) -> pd.DataFrame:
    """
    Segment customers based on RFM scores
    
    Parameters:
    -----------
    rfm_df : pd.DataFrame
        RFM dataframe with scores
    
    Returns:
    --------
    pd.DataFrame
        RFM dataframe with segment labels
    """
    rfm = rfm_df.copy()
    
    def assign_segment(row):
        r, f, m = int(row['r_score']), int(row['f_score']), int(row['m_score'])
        
        if r >= 4 and f >= 4 and m >= 4:
            return 'Champions'
        elif r >= 3 and f >= 3 and m >= 3:
            return 'Loyal Customers'
        elif r >= 4 and f <= 2:
            return 'New Customers'
        elif r >= 3 and f <= 2 and m >= 3:
            return 'Promising'
        elif r >= 3 and f >= 3 and m <= 2:
            return 'Need Attention'
        elif r <= 2 and f >= 3 and m >= 3:
            return 'At Risk'
        elif r <= 2 and f <= 2 and m >= 3:
            return 'Cant Lose Them'
        elif r <= 2 and f >= 2:
            return 'Hibernating'
        else:
            return 'Lost'
    
    rfm['segment'] = rfm.apply(assign_segment, axis=1)
    
    return rfm


def calculate_clv(df: pd.DataFrame,
                  customer_col: str = 'customer_id',
                  amount_col: str = 'amount',
                  date_col: str = 'transaction_date',
                  prediction_months: int = 12) -> pd.DataFrame:
    """
    Calculate Customer Lifetime Value (simplified version)
    
    Parameters:
    -----------
    df : pd.DataFrame
        Transaction dataframe
    customer_col : str
        Name of customer ID column
    amount_col : str
        Name of amount/revenue column
    date_col : str
        Name of transaction date column
    prediction_months : int
        Number of months to predict CLV for
    
    Returns:
    --------
    pd.DataFrame
        CLV dataframe
    """
    # Calculate average purchase value
    avg_purchase = df.groupby(customer_col)[amount_col].mean()
    
    # Calculate purchase frequency
    purchase_freq = df.groupby(customer_col)[date_col].count()
    
    # Calculate customer lifespan (in months)
    customer_lifespan = df.groupby(customer_col)[date_col].agg(
        lambda x: (x.max() - x.min()).days / 30
    )
    customer_lifespan = customer_lifespan.replace(0, 1)  # At least 1 month
    
    # Calculate monthly purchase frequency
    monthly_freq = purchase_freq / customer_lifespan
    
    # Predict CLV
    clv = avg_purchase * monthly_freq * prediction_months
    
    return pd.DataFrame({
        'avg_purchase_value': avg_purchase,
        'purchase_frequency': purchase_freq,
        'avg_monthly_frequency': monthly_freq,
        'predicted_clv': clv
    }).reset_index()


def analyze_product_affinity(df: pd.DataFrame,
                             transaction_col: str = 'transaction_id',
                             product_col: str = 'product_id',
                             min_support: float = 0.01) -> pd.DataFrame:
    """
    Analyze which products are frequently bought together
    
    Parameters:
    -----------
    df : pd.DataFrame
        Transaction items dataframe
    transaction_col : str
        Name of transaction ID column
    product_col : str
        Name of product ID column
    min_support : float
        Minimum support threshold
    
    Returns:
    --------
    pd.DataFrame
        Product pairs with support metrics
    """
    # Create transaction-product matrix
    basket = df.groupby([transaction_col, product_col])[product_col].count().unstack().fillna(0)
    basket = basket.applymap(lambda x: 1 if x > 0 else 0)
    
    # Calculate product co-occurrence
    from itertools import combinations
    
    products = basket.columns.tolist()
    pairs = []
    
    for combo in combinations(products, 2):
        prod_a, prod_b = combo
        support = (basket[prod_a] & basket[prod_b]).sum() / len(basket)
        
        if support >= min_support:
            pairs.append({
                'product_a': prod_a,
                'product_b': prod_b,
                'support': support,
                'transactions': (basket[prod_a] & basket[prod_b]).sum()
            })
    
    return pd.DataFrame(pairs).sort_values('support', ascending=False)
