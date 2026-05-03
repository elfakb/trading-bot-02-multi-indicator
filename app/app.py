# app/app.py
import streamlit as st
import plotly.graph_objects as go
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "src"))

from data import get_data
from indicators import add_all
from signals import add_all_signals
from simulation import simulate

st.set_page_config(page_title="Multi Indicator Trading Bot", layout="wide")
st.title("📈 Multi Indicator Trading Bot")

col1, col2, col3 = st.columns(3)
with col1:
    ticker = st.text_input("Hisse", value="BTC-USD")
with col2:
    period = st.selectbox("Periyot", ["1mo", "3mo", "6mo", "1y"])
with col3:
    initial = st.number_input("Başlangıç ($)", value=1000)

st.divider()

if st.button("Analiz Et"):
    df = get_data(ticker, period)
    df = add_all(df)
    df = add_all_signals(df)
    df.dropna(inplace=True)

    if df.empty:
        st.error("Veri yüklenemedi veya yeterli veri yok. Periyotu artır.")
        st.stop()

    last = df.iloc[-1]

    # Simülasyon — 3 strateji karşılaştırması
    rsi_result = simulate(df, "RSI_signal", initial)
    sma_result = simulate(df, "SMA_signal", initial)
    macd_result = simulate(df, "MACD_signal_label", initial)
    bb_result = simulate(df, "BB_signal", initial)

    # Metrikler
    st.subheader("Strateji Karşılaştırması")
    col1, col2, col3 = st.columns(3)
    col1.metric("RSI Sonuç ($)", rsi_result, delta=round(rsi_result - initial, 2))
    col1.metric("SMA Sonuç ($)", sma_result, delta=round(sma_result - initial, 2))
    col2.metric("MACD Sonuç ($)", macd_result, delta=round(macd_result - initial, 2))
    col3.metric("Bollinger Sonuç ($)", bb_result, delta=round(bb_result - initial, 2))

    st.divider()

    # Son sinyaller
    st.subheader("Son Sinyaller")
    col1, col2, col3 = st.columns(3)
    col1.metric("SMA Sinyal", str(last["SMA_signal"]))
    col2.metric("MACD Sinyal", str(last["MACD_signal_label"]))
    col3.metric("Bollinger Sinyal", str(last["BB_signal"]))

    st.divider()

    # Fiyat + SMA grafiği
    st.subheader("Fiyat & SMA Grafiği")
    st.write("Fiyat grafiği (mavi) ile kısa (turuncu) ve uzun (kırmızı) hareketli ortalamaları karşılaştırarak trend yönünü gözlemleyebilirsiniz. Kesişimler alım/satım sinyali verebilir.")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df["Close"].squeeze(), name="Fiyat", line=dict(color="blue")))
    fig.add_trace(go.Scatter(x=df.index, y=df["SMA_short"].squeeze(), name="SMA 20", line=dict(color="orange")))
    fig.add_trace(go.Scatter(x=df.index, y=df["SMA_long"].squeeze(), name="SMA 50", line=dict(color="red")))
    st.plotly_chart(fig, use_container_width=True)

    # MACD grafiği
    st.subheader("MACD grafiği")
    st.write("MACD, iki hareketli ortalama arasındaki ilişkiyi gösteren bir momentum göstergesidir. MACD çizgisi (mavi) ve sinyal çizgisi (turuncu) kesişimleri alım/satım sinyali verebilir. Histogram (barlar) ise bu iki çizgi arasındaki farkı gösterir.")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=df.index, y=df["MACD"].squeeze(), name="MACD", line=dict(color="blue")))
    fig2.add_trace(go.Scatter(x=df.index, y=df["MACD_signal"].squeeze(), name="Signal", line=dict(color="orange")))
    fig2.add_trace(go.Bar(x=df.index, y=df["MACD_hist"].squeeze(), name="Histogram"))
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("RSI Grafiği")
    st.write("RSI, 0-100 arasında hareket eden bir momentum göstergesidir. Genellikle 30'un altı aşırı satım, 70'in üstü aşırı alım olarak yorumlanır.")
    fig4 = go.Figure()
    fig4.add_trace(go.Scatter(x=df.index, y=df["RSI"].squeeze(), name="RSI", line=dict(color="purple")))
    fig4.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold")
    fig4.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought")
    st.plotly_chart(fig4, use_container_width=True)
    # Bollinger grafiği
    st.subheader("Bollinger Bands")
    st.write("Bollinger Bands, fiyatın hareketli ortalamasının üstünde ve altında çizilen iki banttan oluşur. Fiyat üst banda yaklaştığında aşırı alım, alt banda yaklaştığında aşırı satım sinyali verebilir.")
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=df.index, y=df["Close"].squeeze(), name="Fiyat", line=dict(color="blue")))
    fig3.add_trace(go.Scatter(x=df.index, y=df["BB_upper"].squeeze(), name="Üst Band", line=dict(color="red", dash="dash")))
    fig3.add_trace(go.Scatter(x=df.index, y=df["BB_mid"].squeeze(), name="Orta Band", line=dict(color="gray", dash="dash")))
    fig3.add_trace(go.Scatter(x=df.index, y=df["BB_lower"].squeeze(), name="Alt Band", line=dict(color="green", dash="dash")))
    st.plotly_chart(fig3, use_container_width=True)

    # Tablo
    st.subheader("Son 20 Veri")
    st.dataframe(df[["Close", "SMA_signal", "MACD_signal_label", "BB_signal"]].tail(20))