import matplotlib.pyplot as plt

products = ["Pen", "Book", "Bag"]
revenue = [180, 600, 1500]

plt.bar(products, revenue)
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()
