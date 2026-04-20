import pandas as pd
import pandas_ta as ta
import time
from binance.client import Client

# මෙතනට ඔයාගේ Binance API Keys ලබා දෙන්න
API_KEY = 'ඔබේ_KEY_එක_මෙතනට'
API_SECRET = 'ඔබේ_SECRET_එක_මෙතනට'

client = Client(API_KEY, API_SECRET)

def get_data(symbol):
    bars = client.get_historical_klines(symbol, Client.KLINE_INTERVAL_1MINUTE, "50 minutes ago UTC")
    df = pd.DataFrame(bars, columns=['ts', 'o', 'h', 'l', 'c', 'v', 'ct', 'qv', 'nt', 'tb', 'tq', 'i'])
    df['close'] = df['close'].astype(float)
    df['volume'] = df['volume'].astype(float)
    return df

def nexus_pro_agent():
    symbol = "BTCUSDT"
    print("Nexus Pro AI සක්‍රියයි... Whale signals සහ Flash crashes නිරීක්ෂණය කරයි.")

    while True:
        try:
            df = get_data(symbol)
            last_price = df['close'].iloc[-1]
            prev_price = df['close'].iloc[-2]
            avg_vol = df['volume'].mean()
            curr_vol = df['volume'].iloc[-1]

            # 1. FLASH CRASH LOGIC
            price_drop = ((last_price - prev_price) / prev_price) * 100
            if price_drop < -2.0:
                print(f"FLASH CRASH! මිල: {last_price} - ක්ෂණිකව මිලදී ගන්නවා (Buy)...")
                # client.futures_create_order(symbol=symbol, side='BUY', type='MARKET', quantity=0.001)

            # 2. WHALE TRACKER
            if curr_vol > (avg_vol * 3) and last_price > prev_price:
                print(f"WHALE ALERT! ලොකු ට්‍රේඩර්ලා ඇතුළු වුණා. අපිත් ගන්නවා...")
                # client.futures_create_order(symbol=symbol, side='BUY', type='MARKET', quantity=0.001)

            time.sleep(2) 

        except Exception as e:
            print(f"දෝෂයක්: {e}")
            time.sleep(5)

if __name__ == "__main__":
    nexus_pro_agent()
