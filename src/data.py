#src/data 
import yfinance as yf
import pandas as pd 

def get_data(ticker, period="1y"):
    df = yf.download(ticker, period=period, auto_adjust=True)
    df.columns = df.columns.get_level_values(0)  
    df.dropna(inplace=True)
    return df