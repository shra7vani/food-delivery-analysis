import pandas as pd


df = pd.read_csv("output/final_food_delivery_dataset.csv")
df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True)

print("\n================ BASIC ANALYSIS ================\n")

# 1. Order trends over time
monthly_orders = df.groupby(df['order_date'].dt.month)['order_id'].count()
print("Monthly Orders:")
print(monthly_orders)

# 2. User behavior patterns
user_orders = df.groupby('user_id')['order_id'].count()
print("\nOrders per User (sample):")
print(user_orders.head())

# 3. City-wise performance
city_revenue = df.groupby('city')['total_amount'].sum()
print("\nCity-wise Revenue:")
print(city_revenue)

# 4. Cuisine-wise performance
cuisine_revenue = df.groupby('cuisine')['total_amount'].sum()
print("\nCuisine-wise Revenue:")
print(cuisine_revenue)

# 5. Membership impact
membership_analysis = df.groupby('membership')['total_amount'].mean()
print("\nMembership Impact (Average Spend):")
print(membership_analysis)

# 6. Revenue seasonality
monthly_revenue = df.groupby(df['order_date'].dt.month)['total_amount'].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)

print("\n================ QUESTION-BASED ANALYSIS ================\n")

# Q1: City-wise total revenue from Gold members
print("Q1: Gold members city-wise total revenue")
print(df[df['membership'] == 'Gold'].groupby('city')['total_amount'].sum())

# Q2: Average order value by cuisine
print("\nQ2: Average order value by cuisine")
print(df.groupby('cuisine')['total_amount'].mean())

# Q3: Number of users with total spend greater than 1000
user_total = df.groupby('user_id')['total_amount'].sum()
print("\nQ3: Number of users with total spend > 1000")
print((user_total > 1000).sum())

# Q4: Revenue by restaurant rating range
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ['3.0–3.5', '3.6–4.0', '4.1–4.5', '4.6–5.0']
df['rating_range'] = pd.cut(df['rating'], bins=bins, labels=labels)

print("\nQ4: Revenue by rating range")
print(df.groupby('rating_range')['total_amount'].sum())

# Q5: Average order value by city for Gold members
print("\nQ5: Gold members – average order value by city")
print(df[df['membership'] == 'Gold'].groupby('city')['total_amount'].mean())

# Q6: Cuisine-wise restaurant count and revenue
restaurant_count = df.groupby('cuisine')['restaurant_name_y'].nunique()
revenue = df.groupby('cuisine')['total_amount'].sum()

print("\nQ6: Cuisine vs restaurant count and revenue")
print(pd.concat([restaurant_count, revenue], axis=1))

# Q7: Percentage of orders placed by Gold members
gold_orders = df[df['membership'] == 'Gold'].shape[0]
total_orders = df.shape[0]

print("\nQ7: Percentage of orders placed by Gold members")
print(round((gold_orders / total_orders) * 100), "%")

# Q8: Restaurants with less than 20 orders and highest average order value
restaurant_stats = df.groupby('restaurant_name_y').agg(
    avg_order_value=('total_amount', 'mean'),
    order_count=('order_id', 'count')
)

print("\nQ8: Restaurants with fewer than 20 orders and highest average order value")
print(
    restaurant_stats[restaurant_stats['order_count'] < 20]
    .sort_values('avg_order_value', ascending=False)
    .head()
)

# Q9: Revenue by membership and cuisine
print("\nQ9: Revenue by membership and cuisine")
print(df.groupby(['membership', 'cuisine'])['total_amount'].sum())

# Q10: Revenue by quarter
df['quarter'] = df['order_date'].dt.to_period('Q')

print("\nQ10: Revenue by quarter")
print(df.groupby('quarter')['total_amount'].sum())

print("\n================ FINAL NUMERIC ANSWERS ================\n")

# Final answers summary
print("Total orders placed by Gold members:", gold_orders)
print("Total revenue from Hyderabad (rounded):", round(df[df['city'] == 'Hyderabad']['total_amount'].sum()))
print("Distinct users who placed at least one order:", df['user_id'].nunique())
print("Average order value for Gold members:", round(df[df['membership'] == 'Gold']['total_amount'].mean(), 2))
print("Orders placed for restaurants with rating >= 4.5:", df[df['rating'] >= 4.5].shape[0])

gold_city_revenue = df[df['membership'] == 'Gold'].groupby('city')['total_amount'].sum()
top_gold_city = gold_city_revenue.idxmax()

print("Top revenue city among Gold members:", top_gold_city)
print(
    "Orders in that city:",
    df[(df['membership'] == 'Gold') & (df['city'] == top_gold_city)].shape[0]
)
