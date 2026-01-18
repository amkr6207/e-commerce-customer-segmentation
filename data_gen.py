import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_ecommerce_data(num_customers=500, num_orders=3000):
    np.random.seed(42)
    current_date = datetime(2026, 1, 18)
    
    # 1. Generate Customers
    customer_ids = [f'CUST_{i:04d}' for i in range(1, num_customers + 1)]
    cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego']
    
    customers_df = pd.DataFrame({
        'Customer_ID': customer_ids,
        'City': np.random.choice(cities, num_customers),
        'Join_Date': [current_date - timedelta(days=np.random.randint(30, 730)) for _ in range(num_customers)]
    })
    
    # 2. Generate Orders
    orders = []
    for _ in range(num_orders):
        customer_id = np.random.choice(customer_ids)
        # Select order date between join date and today
        join_date = customers_df.loc[customers_df['Customer_ID'] == customer_id, 'Join_Date'].values[0]
        # Convert join_date (numpy.datetime64) back to datetime object
        join_date = pd.to_datetime(join_date).to_pydatetime()
        
        days_since_join = (current_date - join_date).days
        order_date = join_date + timedelta(days=np.random.randint(0, days_since_join + 1))
        
        order_amount = np.random.exponential(scale=100) + 10  # Exponential distribution for realistic spending
        items_count = np.random.randint(1, 10)
        
        orders.append({
            'Order_ID': f'ORD_{len(orders)+1:05d}',
            'Customer_ID': customer_id,
            'Order_Date': order_date,
            'Total_Amount': round(order_amount, 2),
            'Items_Count': items_count
        })
        
    orders_df = pd.DataFrame(orders)
    
    # Save to CSV
    customers_df.to_csv('customers.csv', index=False)
    orders_df.to_csv('orders.csv', index=False)
    
    print(f"Generated {num_customers} customers and {num_orders} orders.")
    print("Files saved: customers.csv, orders.csv")

if __name__ == "__main__":
    generate_ecommerce_data()
