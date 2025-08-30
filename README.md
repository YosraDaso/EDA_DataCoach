# Airlines Flights Data - Exploratory Data Analysis (EDA)

##Project Overview
This project performs an **Exploratory Data Analysis (EDA)** on an airlines flights dataset with **300k+ rows**.  
The dataset contains flight details such as airline, flight duration, stops, departure/arrival times, ticket class, days left before the flight, and price.  

The main goal of this analysis is to understand:
- How ticket prices vary across different factors (airline, stops, class, cities, etc.)
- Distribution of flight durations and prices
- Impact of booking days in advance on ticket prices

---

## Steps Completed So Far

### **Step 1: Data Cleaning & Overview**
- Removed redundant `index` column  
- Trimmed whitespace in text columns  
- Converted categorical columns to `category` type  
- Applied logical ordering to ordinal features (`stops`, `departure_time`, `arrival_time`)  
- Ensured numeric columns (`duration`, `days_left`, `price`) are properly typed  
- Dropped duplicate rows (none found)  
- Saved cleaned dataset as `airlines_flights_data_clean.csv`  

---

### **Step 2: Univariate Analysis**
- **Numerical Features** (`price`, `duration`, `days_left`):  
  - Histograms with KDE to understand distribution  
- **Categorical Features** (`airline`, `class`, `stops`, `cities`, `departure/arrival times`):  
  - Count plots to visualize frequency  
- Generated summary statistics for all variables  

---

### **Step 3: Bivariate Analysis**
- **Categorical vs Price**: Boxplots showing how ticket prices vary by airline, class, stops, cities, and times of day  
- **Numerical vs Price**:  
  - Scatterplots: `price` vs `duration`, `price` vs `days_left`  
  - Added mean trendline for `days_left` vs `price`  
- **Correlation Heatmap**: Checked correlations among numeric variables (`price`, `duration`, `days_left`)  

---