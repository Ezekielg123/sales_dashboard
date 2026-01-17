import pandas as pd
import plotly.express as px

df = pd.read_csv("sales_data.csv")
df["date"] = pd.to_datetime(df["date"])

monthly_sales = df.groupby(df["date"].dt.month)["revenue"].sum().reset_index()
monthly_sales.columns = ["Month", "Revenue"]

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Revenue",
    title="Monthly Revenue Trend",
    markers=True
)
fig1.show()

product_sales = df.groupby("product")["revenue"].sum().reset_index()

fig2 = px.bar(
    product_sales,
    x="product",
    y="revenue",
    title="Top Selling Products"
)
fig2.show()

category_sales = df.groupby("category")["revenue"].sum().reset_index()

fig3 = px.pie(
    category_sales,
    names="category",
    values="revenue",
    title="Revenue by Category"
)
fig3.show()