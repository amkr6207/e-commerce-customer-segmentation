import pandas as pd
import numpy as np
from datetime import datetime
import os

def perform_rfm_analysis(orders_file='orders.csv'):
    # 1. Load data
    df = pd.read_csv(orders_file, parse_dates=['Order_Date'])
    
    # Snapshot date for Recency calculation (one day after the last order)
    snapshot_date = df['Order_Date'].max() + pd.Timedelta(days=1)
    
    # 2. Calculate RFM Metrics
    rfm = df.groupby('Customer_ID').agg({
        'Order_Date': lambda x: (snapshot_date - x.max()).days,
        'Order_ID': 'count',
        'Total_Amount': 'sum'
    }).reset_index()
    
    rfm.rename(columns={
        'Order_Date': 'Recency',
        'Order_ID': 'Frequency',
        'Total_Amount': 'Monetary'
    }, inplace=True)
    
    # 3. Scoring (1-5) using quintiles
    # Recency: Lower is better (more recent)
    rfm['R'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1])
    
    # Frequency: Higher is better
    # Note: Using rank('first') to handle duplicates in the qcut
    rfm['F'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
    
    # Monetary: Higher is better
    rfm['M'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5])
    
    # Combine scores
    rfm['RFM_Score'] = rfm['R'].astype(str) + rfm['F'].astype(str) + rfm['M'].astype(str)
    
    # 4. Segment Mapping (Simplified Industry Standard)
    def assign_segment(df):
        r = int(df['R'])
        f = int(df['F'])
        m = int(df['M'])
        
        if r >= 4 and f >= 4 and m >= 4:
            return 'Champions'
        elif r >= 3 and f >= 3:
            return 'Loyal Customers'
        elif r >= 4 and f <= 2:
            return 'New Customers'
        elif r <= 2 and f >= 4:
            return 'At Risk'
        elif r <= 2 and f <= 2:
            return 'Lost / Hibernating'
        else:
            return 'Potential Loyalists'

    rfm['Segment'] = rfm.apply(assign_segment, axis=1)
    
    # Save results
    rfm.to_csv('rfm_segments.csv', index=False)
    print("RFM Analysis complete. Segments saved to rfm_segments.csv")
    print(rfm['Segment'].value_counts())
    
    return rfm

if __name__ == "__main__":
    perform_rfm_analysis()
