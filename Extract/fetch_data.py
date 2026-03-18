import requests
import json
import os
from config import API_KEY

def fetch_stock_data(symbol):
    url="https://www.alphavantage.co/query"
    
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol":symbol,
        "outputsize":"compact",
        "apikey":API_KEY
    }
    
    print(f"Fetching data from {symbol}...")
    try:
        response = requests.get(url,params=params,timeout=30)
        response.raise_for_status()
        data=response.json()
        
        if "Time Series (Daily)" not in data:
            raise ValueError(f"Unexpected API response for {symbol}: {data}")
        
        return data
    except requests.exceptions.ConnectionError:
        print("Connection failed. Check your internet.")
        raise
    except requests.exceptions.Timeout:
        print("Request timed out after 30 seconds.")
        raise
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
        raise
    except ValueError as e:
        print(f"Data Error: {e}")
        raise
    
    
    
      
def save_raw_data(data,symbol):
    raw_folder = os.path.join("data","Raw")
    os.makedirs(raw_folder,exist_ok=True)
    
    file_path = os.path.join(raw_folder, f"{symbol}_raw.json")
    
    with open(file_path,"w") as f:
        json.dump(data,f,indent=4)
    
    print(f"Raw data saved to {file_path}")
    return file_path

if __name__ == "__main__":
    symbol = "MSFT"
    data = fetch_stock_data(symbol)
    file_path = save_raw_data(data, symbol)
    print(f"Extract complete. File saved at: {file_path}")