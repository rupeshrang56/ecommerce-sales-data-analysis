import pandas as pd

df = pd.read_excel(r"C:\Users\RUPESH KUMAR\Downloads\ecommerce_sales_project_dataset.xlsx")

print(df.head())


#print(df.tail)



#print(df[(df["Sales"] >10000) | (df["Quantity"] >2)])

#product_sales = df.groupby("Product")["Sales"].sum()

#print(product_sales)

import matplotlib.pyplot as plt



1 ###Product-wise total Sales nikalo.

#product_sales = df.groupby("Product")["Sales"].sum()

#product_sales.plot(kind="pie")

#plt.show()


(2)# Highest Sales Product

#product_sales = df.groupby("Product")["Sales"].sum()
#print("Highest Sales Product:",product_sales.idxmin())

#product_sales.plot(kind="pie", autopct="%1.1f%%")
#plt.show()

(3)# Lowest Sales Product

#product_sales = df.groupby("Product")["Sales"].sum()
#print("Lowest Prodcut sales:",product_sales.idxmin())
#product_sales.plot(kind="bar")
#plt.show()


#product_sales = df.groupby("Product")["Sales"].sum()
#print("Lowest product sales",product_sales.idxmin())
#print("Highest prodcut sales",product_sales.idxmax())

(4)##highest Produsct salea & Lower Prower Product sales

#product_sales = df.groupby("Product")["Sales"].sum()

#print("Lowest Product:", product_sales.idxmin())
#print("Highest Product:", product_sales.idxmax())


(5)##Category wise sales

#Category_Sales = df.groupby("Category")["Sales"].sum()

#print(Category_Sales)

(6)## Highest & Lowest category

#print("Highest Category:", Category_Sales.idxmax())
#print("Lowest category:", Category_Sales.idxmin())

#Category_Sales.plot(kind="pie", autopct="%1.1f%%")

#plt.show()

(7)## Highest & Lowest category & there sales

# print("Highest Category:",Category_Sales.idxmax())
# print("Highest Sales:", Category_Sales.max())

# print("Lowest Category:",Category_Sales.idxmin())
# print("Lowest Sales:", Category_Sales.min())

(8)## city wise sales  & there highest & Lowest sales

#city_Sales = df.groupby("City")["Sales"].sum()
#print(city_Sales)



#print("Highest city;", city_Sales.idxmax())
#print("Lowest city:", city_Sales.idxmin())

#city_Sales = df.groupby("City")["Sales"].sum()
#city_Sales = city_Sales.sort_values(ascending=False)
#print(city_Sales)

#city_Sales.plot(kind="pie", autopct="%1.1f%%")

#plt.show()

(9)## total sales 

#total_sales = df["Sales"].sum()

#print(total_sales)

#print(df["Sales"].sum())



#print(df.groupby("Category")["Sales"].sum())

#print(df.groupby("Category")["Sales"].sum())


(9)#Top 5 Products by Sales
#city_Sales  = df.groupby("City")["Sales"].sum()
#print(city_Sales.sort_values(ascending=True))

#print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5))


#df["Order_Date"] = pd.to_datetime(df["Order_Date"])

(10)## month wise sales

#print(df.groupby(df["Order_Date"].dt.month)["Sales"].sum())

##print("Highest Sales Month:", monthly_Sales.idxmax())
#print("Lowest Sales Month:", monthly_Sales.idxmin())

(11)#Monthly Profit Analysis

#df["Profit"] = df["Sales"] - df["Cost"]


#print(df.groupby("Product")["Profit"].sum().sort_values(ascending=False))

#print(df.groupby("Product")["Profit"].sum().idxmax())
#print(df.groupby("Product")["Profit"].sum().idxmin())

#(14)Aufgabe 14 – Customer-wise Sales Analysis
#print(df.groupby("Customer_ID")["Sales"].sum().sort_values(ascending=False))

#print(df.groupby("Customer_ID")["Sales"].sum().idxmax())
#print(df.groupby("Customer_ID")["Sales"].sum().idxmin())

##(15)Payment Mode Analysis

#print(df.groupby("Payment_Mode")["Sales"].sum().sort_values(ascending=False))

#print(df.groupby("Payment_Mode")["Sales"].sum().idxmax())
#print(df.groupby("Payment_Mode")["Sales"].sum().idxmin())

(16)##Payment Mode-wise Orders

#print(df.groupby("Payment_Mode")["Order_ID"].nunique().sort_values(ascending=False))

(17)##City-wise Profit Analysis

#df["Profit"] = df["Sales"] - df["Cost"]

#print(df.groupby("City")["Profit"].sum().sort_values(ascending=False))

#print(df.groupby("City")["Profit"].sum().idxmax())
#print(df.groupby("City")["Profit"].sum().idxmin())

(18)##City-wise Order Count

#print(df.groupby("City")["Order_ID"].nunique().sort_values(ascending=False))

#print(df.groupby("City")["Order_ID"].nunique().idxmax())
#print(df.groupby("City")["Order_ID"].nunique().idxmin())

##(19) Monthly Sales Chart

import matplotlib.pyplot as plt

#monthly_Sales = df.groupby(df["Order_Date"].dt.month)["Sales"].sum()

#monthly_Sales.plot(kind="bar")
#plt.show()

#print("Highest Sales month:",monthly_Sales.idxmax())
#print("Lowest Sales Month:",monthly_Sales.idxmin())

#print("Highest Sales month:", monthly_Sales.max())
#print("Lowest Sales month:", monthly_Sales.min())


#monthly_Sales = df.groupby(df["Order_Date"].dt.month)["Sales"].sum().sort_values(ascending=False)

#print(monthly_Sales)

#monthly_Sales.plot(kind="pie" , autopct="%1.1f%%")
#plt.show()

(20)## customer_Sales 

customer_Sales = df.groupby("Customer_ID")["Sales"].sum().sort_values(ascending=False)
#customer_Sales.plot(kind="pie" , autopct = "%1.1f%%")
#plt.show()


#print("Highest Customer:", customer_Sales.idxmax())
#print("Lowest Customer:", customer_Sales.idxmin())

#print("Highest Customer:", customer_Sales.max())
#print("Lowest Customer:", customer_Sales.min())

##(21)Monthly Sales & Profit

df["Profit"] = df["Sales"] - df["Cost"]
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_Sales = df.groupby(df["Order_Date"].dt.month)[["Sales" , "Profit"]].sum()
#print(monthly_Sales)

#monthly_Sales["Sales"].plot(kind="pie",autopct="%1.1f%%")
#plt.show()

##(22) Monthly Sales Growth (%)

monthly_Sales = df.groupby(df["Order_Date"].dt.month)[["Sales", "Profit"]].sum()

#monthly_Growth = monthly_Sales["Sales"].pct_change()*100

#print(monthly_Growth)

#print("highest monthly Growth:",monthly_Growth.idxmax())
#print("lowest monthly Growth",monthly_Growth.idxmin())

#monthly_Growth.plot(kind="bar")

#plt.show()

#print(monthly_Sales.loc[[10,11],"Sales"])

#df["month"] = df["Order_Date"].dt.month

#print(df.groupby("month")["Order_ID"].nunique().loc[[4,5]])


#df["Order_Date"] = pd.to_datetime(df["Order_Date"])
#df["month"] = df["Order_Date"].dt.month

#monthly_aov = monthly_Sales["Sales"] / df.groupby("month")["Order_ID"].nunique()

#(23)print(monthly_aov)



df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["month"] = df["Order_Date"].dt.month

category_sales = df.groupby(["month", "Category"])["Sales"].sum().unstack()

print(category_sales)

for i in range(15,100,22):
    print("Rahul", "aman")
