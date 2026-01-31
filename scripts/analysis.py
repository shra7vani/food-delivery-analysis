#first slide

# import pandas as pd

# # Load final dataset
# df = pd.read_csv("output/final_food_delivery_dataset.csv")

# # Fix date format
# df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True)

# print("\n================ BASIC ANALYSIS ================\n")

# # 1. Order trends over time
# monthly_orders = df.groupby(df['order_date'].dt.month)['order_id'].count()
# print("📈 Monthly Orders:")
# print(monthly_orders)

# # 2. User behavior patterns
# user_orders = df.groupby('user_id')['order_id'].count()
# print("\n👤 Orders per User (sample):")
# print(user_orders.head())

# # 3. City-wise performance
# city_revenue = df.groupby('city')['total_amount'].sum()
# print("\n🌍 City-wise Revenue:")
# print(city_revenue)

# # 4. Cuisine-wise performance
# cuisine_revenue = df.groupby('cuisine')['total_amount'].sum()
# print("\n🍽️ Cuisine-wise Revenue:")
# print(cuisine_revenue)

# # 5. Membership impact
# membership_analysis = df.groupby('membership')['total_amount'].mean()
# print("\n👑 Membership Impact (Average Spend):")
# print(membership_analysis)

# # 6. Revenue seasonality
# monthly_revenue = df.groupby(df['order_date'].dt.month)['total_amount'].sum()
# print("\n💰 Monthly Revenue:")
# print(monthly_revenue)

# print("\n================ QUESTIONS ANSWERS ================\n")

# # Q1
# print("Q1: Gold members city-wise total revenue")
# print(df[df['membership'] == 'Gold'].groupby('city')['total_amount'].sum())

# # Q2
# print("\nQ2: Average order value by cuisine")
# print(df.groupby('cuisine')['total_amount'].mean())

# # Q3
# user_total = df.groupby('user_id')['total_amount'].sum()
# print("\nQ3: Number of users with total spend > 1000")
# print((user_total > 1000).sum())

# # Q4
# bins = [3.0, 3.5, 4.0, 4.5, 5.0]
# labels = ['3.0–3.5', '3.6–4.0', '4.1–4.5', '4.6–5.0']
# df['rating_range'] = pd.cut(df['rating'], bins=bins, labels=labels)

# print("\nQ4: Revenue by rating range")
# print(df.groupby('rating_range')['total_amount'].sum())

# # Q5
# print("\nQ5: Gold members – average order value by city")
# print(df[df['membership'] == 'Gold'].groupby('city')['total_amount'].mean())

# # Q6
# restaurant_count = df.groupby('cuisine')['restaurant_name_y'].nunique()
# revenue = df.groupby('cuisine')['total_amount'].sum()
# print("\nQ6: Cuisine vs restaurant count & revenue")
# print(pd.concat([restaurant_count, revenue], axis=1))

# # Q7
# gold_orders = df[df['membership'] == 'Gold'].shape[0]
# total_orders = df.shape[0]
# print("\nQ7: % of orders by Gold members")
# print(round((gold_orders / total_orders) * 100), "%")

# # Q8
# restaurant_stats = df.groupby('restaurant_name_y').agg(
#     avg_order=('total_amount', 'mean'),
#     order_count=('order_id', 'count')
# )

# print("\nQ8: Restaurants with <20 orders and highest avg value")
# print(
#     restaurant_stats[restaurant_stats['order_count'] < 20]
#     .sort_values('avg_order', ascending=False)
#     .head()
# )

# # Q9
# print("\nQ9: Revenue by Membership + Cuisine")
# print(df.groupby(['membership', 'cuisine'])['total_amount'].sum())

# # Q10
# df['quarter'] = df['order_date'].dt.to_period('Q')
# print("\nQ10: Revenue by Quarter")
# print(df.groupby('quarter')['total_amount'].sum())

# #################################################

# import pandas as pd

# # Load dataset
# df = pd.read_csv("output/final_food_delivery_dataset.csv")
# df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True)

# print("\n================ FINAL ANSWERS ================\n")

# # Q1: Total orders placed by Gold members
# gold_orders = df[df['membership'] == 'Gold'].shape[0]
# print("1️⃣ Total orders by Gold members:", gold_orders)

# # Q2: Total revenue from Hyderabad (rounded)
# hyderabad_revenue = df[df['city'] == 'Hyderabad']['total_amount'].sum()
# print("2️⃣ Hyderabad total revenue (rounded):", round(hyderabad_revenue))

# # Q3: Distinct users who placed at least one order
# distinct_users = df['user_id'].nunique()
# print("3️⃣ Distinct users who placed orders:", distinct_users)

# # Q4: Average order value for Gold members (rounded to 2 decimals)
# gold_avg_order = df[df['membership'] == 'Gold']['total_amount'].mean()
# print("4️⃣ Average order value for Gold members:", round(gold_avg_order, 2))

# # Q5: Orders placed for restaurants with rating ≥ 4.5
# high_rating_orders = df[df['rating'] >= 4.5].shape[0]
# print("5️⃣ Orders with rating ≥ 4.5:", high_rating_orders)

# # Q6: Orders placed in top revenue city among Gold members
# gold_city_revenue = (
#     df[df['membership'] == 'Gold']
#     .groupby('city')['total_amount']
#     .sum()
# )

# top_gold_city = gold_city_revenue.idxmax()

# orders_top_gold_city = df[
#     (df['membership'] == 'Gold') &
#     (df['city'] == top_gold_city)
# ].shape[0]

# print("6️⃣ Top Gold revenue city:", top_gold_city)
# print("   Orders in that city:", orders_top_gold_city)
############################################