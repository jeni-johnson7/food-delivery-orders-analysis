import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("orders.csv", encoding="utf-8")

# Cleaning
df["date"] = pd.to_datetime(df["date"])
df["spec"] = df["spec"].fillna("Unknown")
df["Year"] = df["date"].dt.year
df["Month"] = df["date"].dt.month_name()
df["Weekday"] = df["date"].dt.day_name()
df["total_orders"] = df["successful_orders"] + df["fail_orders"]

print("Shape:", df.shape)
print("Date range:", df["date"].min(), "to", df["date"].max())
print(df[["successful_orders", "fail_orders"]].describe())

# Overall
succ = df["successful_orders"].sum()
fail = df["fail_orders"].sum()
print("\nSuccessful:", succ, "Failed:", fail)
print("Failure rate %:", round(fail / (succ + fail) * 100, 2))

# City-wise
city = df.groupby("city_id")[["successful_orders", "fail_orders"]].sum()
city["fail_rate"] = (city["fail_orders"] / (city["successful_orders"] + city["fail_orders"]) * 100).round(2)
print("\nCity-wise:\n", city.sort_values("successful_orders", ascending=False).head(10))

# Cuisine (spec)
cuisine = df.groupby("spec")["successful_orders"].sum().sort_values(ascending=False)
print("\nTop 10 cuisines:\n", cuisine.head(10))

# Month trend
month_order = ["January","February","March","April","May","June","July","August","September","October","November","December"]
monthly = df.groupby("Month")["successful_orders"].sum().reindex(month_order).dropna()
print("\nMonthly:\n", monthly)

# Weekday
week_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
weekday = df.groupby("Weekday")["successful_orders"].sum().reindex(week_order)
print("\nWeekday:\n", weekday)

# Top vendors
vendor = df.groupby("vendor_id")["successful_orders"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 vendors:\n", vendor)
# English names for cuisines
names = {"Бургеры": "Burgers", "Суши": "Sushi", "Пицца": "Pizza", "Русская": "Russian",
         "Шаурма": "Shawarma", "Шашлыки": "Kebabs", "Фастфуд": "Fast Food",
         "Сэндвичи": "Sandwiches", "Мясо": "Meat", "Грузинская": "Georgian"}

def bar(series, title, fname, horizontal=False):
    plt.figure(figsize=(10, 6))
    ax = series.plot(kind="barh" if horizontal else "bar", color="#2E75B6")
    plt.title(title)
    for c in ax.containers:
        ax.bar_label(c, fmt="%.0f", fontsize=9)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(fname, dpi=150)
    plt.close()

top_c = cuisine.head(10).copy()
top_c.index = [names.get(i, i) for i in top_c.index]
bar(top_c.sort_values(), "Top 10 Cuisines by Successful Orders", "cuisine_orders.png", horizontal=True)

city_orders = city["successful_orders"].sort_values(ascending=False)
city_orders.index = ["City " + str(i) for i in city_orders.index]
bar(city_orders, "City-wise Successful Orders", "city_orders.png")

city_fail = city["fail_rate"].sort_values(ascending=False)
city_fail.index = ["City " + str(i) for i in city_fail.index]
bar(city_fail, "City-wise Order Failure Rate (%)", "city_failure_rate.png")

bar(weekday, "Weekday-wise Successful Orders", "weekday_orders.png")
bar(monthly, "Monthly Successful Orders (Jun-Sep 2019)", "monthly_orders.png")