# Multi-class Classification Example without sklearn
# Using Matplotlib for color ful visualization 🎨

import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create some sample data (X and y)
# Each color reresents a different class
x_class1 = np.random.rand(10, 2) + 1 # Class 1
x_class2 = np.random.rand(10, 2) + 3 # Class 2
x_class3 = np.random.rand(10, 2) + 5 # Class 3

# Combine all data
X = np.vstack((x_class1, x_class2, x_class3))
y = np.array([0]*10 + [1]*10 + [2]*10)  # Class labels (0, 1, 2)

# Step 2: Check how many unique classes
unique_classes = np.unique(y)
print("Classes found:", unique_classes)

if len(unique_classes) > 2:
    print("✅ This is a MUTI- CLASS classification problem!")
else:
    print("❌ This is NOT a multi-class classification problem.")

# Step 3: Visualize the data
plt.figure(figsize=(8, 4))
plt.scatter(x_class1[:, 0], x_class1[:, 1], color='red', label='Class 1 🍎')
plt.scatter(x_class2[:, 0], x_class2[:, 1], color='green', label='Class 2 🥦')
plt.scatter(x_class3[:, 0], x_class3[:, 1], color='blue', label='Class 3 🐳')

plt.title("Multi-class Classification Example")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()