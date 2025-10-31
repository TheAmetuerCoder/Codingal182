import numpy as np
import matplotlib.pyplot as plt

num = [1, 10, 50, 100]
means = []

for j in num:
    np.random.seed(1)
    x = [np.mean(np.random.randint(0, j, 1000)) for _ in range(1000)]
    means.append(x)

fig, ax = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle("Sampling Distributions of Means for Different Sample Sizes", fontsize=14)

k = 0
for i in range(2):
    for j in range(2):
        ax[i, j].hist(means[k], bins=10, density=True, color='lightgreen', edgecolor='black')
        ax[i, j].set_title(f"Sample Size = {num[k]}")
        ax[i, j].set_xlabel("Sample Mean")
        ax[i, j].set_ylabel("Density")
        k += 1

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()