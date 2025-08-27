import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import variation

# Load data
df = pd.read_csv('airline-passengers.csv')
data = df.to_numpy()

sns.histplot(df["price"], bins=40, kde=True)  # kde=True adds smooth density curve
plt.title("Distribution of Price")
plt.show()
