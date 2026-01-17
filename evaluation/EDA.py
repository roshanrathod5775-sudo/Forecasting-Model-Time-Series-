import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# Time series plot
def plot_time_series(series, title="Time Series", ylabel="Value"):
    plt.figure(figsize=(10,5))
    plt.plot(series)
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.show()

# ACF & PACF plots
def plot_acf_pacf_series(series, lags=6):
    plt.figure(figsize=(12,5))
    plt.subplot(1,2,1)
    plot_acf(series, lags=lags, ax=plt.gca())
    plt.subplot(1,2,2)
    plot_pacf(series, lags=lags, ax=plt.gca(), method="ywm")
    plt.show()

# Forecast vs historical
def plot_forecast(history, forecast_df, label_forecast="Forecast"):
    plt.figure(figsize=(10,5))
    plt.plot(history.index, history.values, label="Historical")
    plt.plot(forecast_df.index, forecast_df.values, linestyle="--", marker='o', color='red', label=label_forecast)
    plt.title("Forecast vs Historical")
    plt.xlabel("Year")
    plt.ylabel("Value")
    plt.legend()
    plt.grid(True)
    plt.show()
