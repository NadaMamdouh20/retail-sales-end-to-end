
import pandas as pd
df=pd.read_excel(r"C:\Users\NADA\Desktop\PROJECT\Customers edit.xlsx",sheet_name=None)
Customers=df["Customers"]
Products=df["Products"]
Region=df["Region"]
Returns=df["Returns"] 
Stores=df["Stores"]
Calendar=df["Calendar"]
Sales2017=df["Sales 2017"]
Sales2018=df["Sales 2018"]


# # # =================================Customers================================
print(Customers.info())
Customers["last_name"]=Customers["last_name"].fillna("unknown")
print(Customers[Customers["last_name"].isna()])


# =================================Products================================
Products["recyclable"]=Products["recyclable"].fillna(0).astype(int)
Products["low_fat"]=Products["low_fat"].fillna(0).astype(int)
Products["Revenue"]=(Products["product_retail_price"]-Products["product_cost"]).astype(float)

# =================================Stores================================
Stores["Area_ratio"]=(( Stores["grocery_sqft"]/Stores["total_sqft"])*100).round(0).astype(int)
print(Stores["Area_ratio"])

# =================================Region================================

#remove duplicates
Region = Region.drop_duplicates(subset=["sales_district","sales_region"])
# =================================total sales================================
totalsales=pd.concat([Sales2017,Sales2018],ignore_index=True)



Customers.to_csv(r"C:\Users\NADA\Desktop\Customers.csv", index=False)
Products.to_csv(r"C:\Users\NADA\Desktop\Products.csv", index=False)
Region.to_csv(r"C:\Users\NADA\Desktop\Region.csv", index=False)
Returns.to_csv(r"C:\Users\NADA\Desktop\Returns.csv", index=False)
Stores.to_csv(r"C:\Users\NADA\Desktop\Stores.csv", index=False)
Calendar.to_csv(r"C:\Users\NADA\Desktop\Calendar.csv", index=False)
Sales2017.to_csv(r"C:\Users\NADA\Desktop\Sales2017.csv", index=False)
Sales2018.to_csv(r"C:\Users\NADA\Desktop\Sales2018.csv", index=False)
totalsales.to_csv(r"C:\Users\NADA\Desktop\totalsales.csv", index=False)