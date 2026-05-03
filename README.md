# Multi Indicator Bot

Bu projede RSI, SMA, MACD ve Bollinger Bands indikatörlerini karşılaştıp hangi indikatörün daha doğru sinyal verdiğini gösteren bir trading botu yapılmıştır

## Projenin akışı

- 1- 4 farklı indikatör hesaplınıyor: RSI, SMA, MACD, Bollinger Bands
- 2- Her indikatör için BUY/SELL/HOLD sinyali üretilir
- 3- stratejileri aynı sermayeyle simüle edip karşılaştırılır

## Sonuçlar

| Strateji | Sinyal Mantığı |
|----------|---------------|
| RSI | < 30 BUY, > 70 SELL |
| SMA | Kısa > Uzun BUY, Kısa < Uzun SELL |
| MACD | MACD > Signal BUY, MACD < Signal SELL |
| Bollinger | Fiyat < Alt Band BUY, Fiyat > Üst Band SELL |


## Nasıl Çalıştırılır?

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

## Demo


https://github.com/user-attachments/assets/4cb026d1-e501-4fc2-b279-96ce68d30590



### Açılış Sayfası
![Açılış](screenshots/acilis_sayfasi.png)

### Analiz Sonuçları
![Analiz Sonuçları](screenshots/analiz_sonuçları.png)

### SMA Grafiği
![SMA](screenshots/SMA.png)

### MACD Grafiği
![MACD](screenshots/MACD.png)

### RSI Grafiği
![RSI](screenshots/RSI.png)

### Bollinger Bands Grafiği
![Bollinger Bands](screenshots/Bollinger_Bands.png)


### 20 Günlük Analiz
![20 Günlük Analiz](screenshots/20_gunluk_analiz.png)

