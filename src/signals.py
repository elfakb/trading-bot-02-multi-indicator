# src/signals.py

def sma_signals(df):
    df["SMA_signal"] = "HOLD"
    df.loc[df["SMA_short"] > df["SMA_long"], "SMA_signal"] = "BUY"
    df.loc[df["SMA_short"] < df["SMA_long"], "SMA_signal"] = "SELL"
    return df

def macd_signals(df):
    df["MACD_signal_label"] = "HOLD"
    df.loc[df["MACD"] > df["MACD_signal"], "MACD_signal_label"] = "BUY"
    df.loc[df["MACD"] < df["MACD_signal"], "MACD_signal_label"] = "SELL"
    return df

def bollinger_signals(df):
    df["BB_signal"] = "HOLD"
    df.loc[df["Close"].squeeze() < df["BB_lower"].squeeze(), "BB_signal"] = "BUY"
    df.loc[df["Close"].squeeze() > df["BB_upper"].squeeze(), "BB_signal"] = "SELL"
    return df
def rsi_signals(df, oversold=30, overbought=70):
    df["RSI_signal"] = "HOLD"
    df.loc[df["RSI"] < oversold, "RSI_signal"] = "BUY"
    df.loc[df["RSI"] > overbought, "RSI_signal"] = "SELL"
    return df
def add_all_signals(df):
    df = sma_signals(df)
    df = macd_signals(df)
    df = bollinger_signals(df)
    df = rsi_signals(df)
    return df