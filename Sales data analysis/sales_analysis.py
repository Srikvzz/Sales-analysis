import numpy as np
import matplotlib.pyplot as plt


sales = np.array([25, 28, 35, 40, 42, 38, 45, 50, 48, 46, 44, 39])
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

total_sales = np.sum(sales)
average_sales = np.mean(sales)
best_month = months[np.argmax(sales)]
worst_month = months[np.argmin(sales)]

print(f"Total Yearly Sales: ${total_sales*1000}")
print(f"Average Monthly Sales: ${average_sales*1000:.2f}")
print(f"Best Month: {best_month}")
print(f"Worst Month: {worst_month}")

if sales[-1] > sales[0]:
    print("Sales have increased over the year 📈")
else:
    print("Sales have decreased over the year 📉")

plt.figure(figsize=(10,5))
plt.plot(months, sales, marker='o', color='blue', label='Sales Trend')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales (in $1000)')
plt.grid(True)
plt.legend()
plt.savefig("sales_trend.png")
plt.show()


plt.figure(figsize=(10,5))
plt.bar(months, sales, color='orange')
plt.title('Monthly Sales Comparison')
plt.xlabel('Month')
plt.ylabel('Sales (in $1000)')
plt.savefig("sales_comparison.png")
plt.show()


quarters = ['Jan-Mar', 'Apr-Jun', 'Jul-Sep', 'Oct-Dec']
quarterly_sales = [
    np.sum(sales[0:3]), 
    np.sum(sales[3:6]),  
    np.sum(sales[6:9]),  
    np.sum(sales[9:12])  
]
plt.figure(figsize=(6,6))
plt.pie(quarterly_sales, labels=quarters, autopct='%1.1f%%', startangle=90)
plt.title('Quarterly Sales Contribution')
plt.savefig("sales_quarterly.png")
plt.show()
