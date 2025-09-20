import yfinance as yf
import pandas as pd
import os

def read_tickers(filename):
    with open(filename, 'r') as f:
        return [line.strip() for line in f if line.strip()]

def fetch_data(ticker):
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        return {
            'Ticker': ticker,
            'Price': info.get('currentPrice'),
            'Volume': info.get('volume'),
            'PE Ratio': info.get('trailingPE'),
            'EPS': info.get('trailingEps'),
            '52W High': info.get('fiftyTwoWeekHigh'),
            '52W Low': info.get('fiftyTwoWeekLow'),
            'Dividend Yield': info.get('dividendYield'),
            'Market Cap': info.get('marketCap'),
            'Sector': info.get('sector'),
            'Industry': info.get('industry')
        }
    except Exception as e:
        print(f"⚠️ Error fetching data for {ticker}: {e}")
        return {'Ticker': ticker, 'Error': str(e)}

def build_dataframe(tickers):
    rows = []
    for ticker in tickers:
        print(f"Fetching data for {ticker}...")
        data = fetch_data(ticker)
        rows.append(data)
    return pd.DataFrame(rows)

def main():
    usa_tickers = read_tickers('USA1.txt')
    canada_tickers = read_tickers('Canada1.txt')

    usa_df = build_dataframe(usa_tickers)
    canada_df = build_dataframe(canada_tickers)

    combined_df = pd.concat([usa_df, canada_df], ignore_index=True)
    combined_df.to_excel('YahooFinance_Report.xlsx', index=False)
    print("\n✅ Report saved as YahooFinance_Report.xlsx")

if __name__ == "__main__":
    main()