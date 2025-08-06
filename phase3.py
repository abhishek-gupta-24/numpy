import numpy as np
import matplotlib.pyplot as plt
#Data structure: [restaurant_id,2021,2022,2023,2024]

sales_data = np.array([
    [101, 15000, 16000, 17000, 18000],
    [102, 20000, 21000, 22000, 23000],
    [103, 25000, 26000, 27000, 28000],
    [104, 30000, 31000, 32000, 33000],
    [105, 35000, 36000, 37000, 38000],
    [106, 40000, 41000, 42000, 43000],
    [107, 45000, 46000, 47000, 48000],
    [108, 50000, 51000, 52000, 53000]]
)


print("==========Zomato Sales Analysis============")
print("Sales Datat shape :", sales_data.shape)
print("Sales data for first 3 restaurants:\n",sales_data[:3,:]) 


# use of numpy functions to analyze the data
total_sales=np.sum(sales_data[:,1:],axis=0)
print("Total sales for each year:\n", total_sales)

minSales=np.min(sales_data[:,1:],axis=0)
print("Minimum sales for each year:\n", minSales)

maxSales=np.max(sales_data[:,1:],axis=0)
print("Maximum sales for each year:\n", maxSales)

avg_sale=np.mean(sales_data[:,1:],axis=0)
print("Average sales for each year:\n", avg_sale)

cumsum=np.cumsum(sales_data[:,1:],axis=1)
print("Cumulative sales for each year:\n", cumsum)



#vector operations
vector1 = np.array([1, 2, 3, 4, 5])
vector2 = np.array([6, 7, 8, 9, 10])

print("Vector addition: ", vector1 + vector2)

print("\n Multiplication vector", vector1 * vector2)

print("\nDot Product", np.dot(vector1, vector2))

angle = np.arccos(np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2)))
print(angle)


#vectorized operations
restaurant_types = np.array(['biryani', 'chinese', 'pizza', 'burger', 'cafe'])
vectorized_upper = np.vectorize(str.upper)
print("Vectorized Upper", vectorized_upper(restaurant_types))

# Monthly average sales calculation
# Assuming the sales data is for 12 months, we can calculate the monthly average
monthly_avg = sales_data[:, 1:] / 12

print(monthly_avg)