# Stock Market Data Visualization

A Python project that visualizes stock market data using Pandas, Matplotlib, and Seaborn.

## Features
- Closing price line chart for all companies
- Total return bar chart
- Daily returns box plot for risk comparison
- Correlation heatmap
- Moving averages and trading volume chart
- Candlestick chart for the latest 60 trading days
- Growth chart for an investment of Rs. 100
- Printed summary of key insights

## Requirements
- Python 3
- pandas
- matplotlib
- seaborn

## Installation
```bash
pip install -r requirements.txt
```

## Dataset
Place `stock_data.csv` in the same folder as `app.py`.

The CSV must contain these columns:
`Date`, `Company`, `Open`, `High`, `Low`, `Close`, `Volume`.

## Run
```bash
python app.py
```

You can also paste the code into a Jupyter Notebook cell and run it with Shift + Enter.

## Note
The report describes a sample dataset containing five fictional companies. The CSV dataset itself was not included in the uploaded report, so it must be added separately before running the program.
