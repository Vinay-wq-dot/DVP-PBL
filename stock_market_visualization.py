# Stock Market Data Visualization
# Source: Stock Market Data Visualization Report, page 6
# Keep stock_data.csv in the same folder as this Python file.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# ---------- 1: Load and prepare data ----------
df = pd.read_csv("stock_data.csv", parse_dates=["Date"])
close = df.pivot(index="Date", columns="Company", values="Close")
returns = close.pct_change().dropna()

print("Shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print(df.head())

# ---------- 2: Dashboard ----------
fig, ax = plt.subplots(2, 2, figsize=(14, 9))

close.plot(ax=ax[0, 0], title="Closing Price of All Companies")
ax[0, 0].set_ylim(400, 3700)
ax[0, 0].legend(ncol=3, fontsize=8, loc="upper center")

((close.iloc[-1] / close.iloc[0] - 1) * 100).plot(
    kind="bar", ax=ax[0, 1], title="Total Return 2023-24 (%)"
)
returns.plot(kind="box", ax=ax[1, 0], title="Daily Returns (Risk)")
sns.heatmap(
    returns.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax[1, 1]
)
ax[1, 1].set_title("Correlation of Daily Returns")

plt.tight_layout()
plt.show()

# ---------- 3: Moving averages and volume ----------
s = df[df.Company == "AlphaTech"].set_index("Date")
fig, ax = plt.subplots(
    2, 1, figsize=(14, 7), sharex=True,
    gridspec_kw={"height_ratios": [3, 1]}
)

ax[0].plot(s["Close"], label="Close")
ax[0].plot(s["Close"].rolling(20).mean(), label="20-day MA")
ax[0].plot(s["Close"].rolling(50).mean(), label="50-day MA")
ax[0].set_title("AlphaTech: Price with Moving Averages")
ax[0].legend()

ax[1].bar(s.index, s["Volume"], color="gray")
ax[1].set_title("Volume")

plt.tight_layout()
plt.show()

# ---------- 4: Candlestick chart ----------
d = s.tail(60)
up = d.Close >= d.Open

plt.figure(figsize=(14, 5))
plt.vlines(d.index, d.Low, d.High, color="black", linewidth=1)
plt.bar(
    d.index[up], (d.Close - d.Open)[up],
    bottom=d.Open[up], color="green", width=0.6
)
plt.bar(
    d.index[~up], (d.Open - d.Close)[~up],
    bottom=d.Close[~up], color="red", width=0.6
)
plt.title("AlphaTech Candlestick Chart (green = up day, red = down day)")
plt.show()

# ---------- 5: Growth of Rs. 100 invested ----------
growth = 100 * (1 + returns).cumprod()
growth.plot(
    figsize=(14, 5),
    title="Growth of Rs. 100 Invested in Each Company"
)
plt.ylabel("Value (Rs.)")
plt.show()

# ---------- 6: Key insights ----------
total = (close.iloc[-1] / close.iloc[0] - 1) * 100
c = returns.corr().where(lambda x: x < 1).stack()

print("Best performer      :", total.idxmax(),
      f"({total.max():.1f}% total return)")
print("Weakest performer   :", total.idxmin(),
      f"({total.min():.1f}% total return)")
print("Most volatile stock :", returns.std().idxmax(),
      f"(daily std {returns.std().max() * 100:.2f}%)")
print("Safest stock        :", returns.std().idxmin(),
      f"(daily std {returns.std().min() * 100:.2f}%)")
print("Biggest 1-day gain  :", returns.max().idxmax(),
      f"({returns.max().max() * 100:.1f}%)")
print("Most correlated pair:", c.idxmax(), f"({c.max():.2f})")
