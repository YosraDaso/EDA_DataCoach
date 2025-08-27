import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import variation

# Load data
df = pd.read_csv('airline_flights_data.csv')
data = df.to_numpy()