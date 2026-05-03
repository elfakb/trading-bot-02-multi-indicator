# src/indicators.py
import pandas as pd

# rsi hesaplama : formülü 100 - (100 / (1 + RS)) şeklindedir. RS ise ortalama kazanç / ortalama kayıp olarak hesaplanır.
def calculate_rsi(df, period=14):
    delta = df["Close"].diff() # fiyatı önceki güne göre farkını alır
    gain = delta.where(delta > 0, 0) # gain ile pozitif  farkları alırız
    loss = -delta.where(delta < 0, 0) # loss ile negatif farkları alırız ve negatif olduğu için - ile çarparız
    avg_gain = gain.rolling(period).mean() # ortalalma kazanç 14 günlük hareketli ortalama ile hesaplanır
    avg_loss = loss.rolling(period).mean() # ortalama kayıp 14 günlük hareketli ortalama ile hesaplanır
    rs = avg_gain / avg_loss # RS hesaplanır
    df["RSI"] = 100 - (100 / (1 + rs))
    return df



# simple moving average (sma) hesaplama : belirli bir dönemdeki kapanış fiyatlarının ortalamasını alır. genellikle 20 ve 50 günlük sma kullanılır.
# sonuç analizi : sma20 > sma50 ise yükseliş trendi = al , sma20 < sma50 ise düşüş trendi = sat olarak yorumlanır.
def calculate_sma(df , short = 20 ,long = 50):
    df["SMA_short"] = df["Close"].rolling(short).mean()
    df["SMA_long"] = df["Close"].rolling(long).mean()

    return df

# macd hesaplama : ema 12 - ema 26 (14 günlük hareketli ortalama) ile hesaplanır. macd sinyal çizgisi ise macd nin 9 günlük hareketli ortalamasıdır. macd histogramı ise macd ile sinyal çizgisi arasındaki farktır.
def calculate_macd(df, short = 12, long = 26 , signal = 9):
    df["EMA_12"] = df["Close"].ewm(span = short).mean()
    df["EMA_26"] = df["Close"].ewm(span = long).mean()
    df["MACD"] = df["EMA_12"]- df["EMA_26"]

    df["MACD_signal"] = df["MACD"].ewm(span= signal).mean()
    df["MACD_hist"] = df["MACD"] - df["MACD_signal"]
    return df
# 
def calculate_bollinger_bands(df, period = 20 , std= 2):
    df["BB_mid"] = df["Close"].rolling(20).mean()
    df["BB_upper"] = df["BB_mid"] + std*df["Close"].rolling(period).std()
    df["BB_lower"] = df["BB_mid"] - std*df["Close"].rolling(period).std()
    return df

def add_all(df):
    df = calculate_sma(df)
    df = calculate_macd(df)
    df = calculate_bollinger_bands(df)
    df = calculate_rsi(df)
    return df




  