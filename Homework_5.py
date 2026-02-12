import numpy as np
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales_2024 = [100, 120, 140, 160]
sales_2025 = [110, 130, 150, 180]

x = np.arange(len(months))
width = 0.35

plt.bar(x - width/2, sales_2024, width, label="2024")
plt.bar(x + width/2, sales_2025, width, label="2025")

plt.title("Monthly Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(x, months)
plt.legend()
plt.grid(axis='y')
plt.tight_layout()
plt.show()