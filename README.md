# Food Delivery Orders Analysis

Python analysis of 96,118 daily restaurant order records from June to September 2019, covering 853,278 successful and 40,066 failed orders.

## Tools
Python, Pandas, Matplotlib

## What I did
- Loaded and cleaned the data (date conversion, 385 missing cuisine values filled as "Unknown", duplicate check)
- Created Month, Weekday and total order features
- Analyzed orders by city, cuisine, month and weekday
- Calculated the order failure rate overall and for each city
- Built charts for each analysis

## Key Insights
- Overall order failure rate is 4.48%
- City 24 has the highest failure rate (5.89%), City 25 the lowest (3.62%)
- City 23 has the most successful orders (about 32.6%)
- Burgers (40.7%), Sushi (21.5%) and Pizza (15.3%) together make up about 77.5% of successful orders
- Thursday to Saturday generate about 47.7% of orders, and Friday is the busiest day
- Friday has about 28% more orders than Sunday
- Monthly orders stay fairly stable; July is the highest and September the lowest (about 6% lower)

## Charts
![Top Cuisines](cuisine_orders.png)
![City Orders](city_orders.png)
![City Failure Rate](city_failure_rate.png)
![Weekday Orders](weekday_orders.png)
![Monthly Orders](monthly_orders.png)

## Limitations
The dataset has no price, customer or order time columns, so revenue and peak hour analysis are not possible. Cuisine names in the original data are in Russian and were translated to English for the charts.

## Dataset
Food delivery orders dataset from Kaggle.
