import pandas as pd
import json
import os

def load_raw_data(symbol):
    file_path =os.path.join("data","Raw",f"{symbol}_raw.json")
    
    with open(file_path,"r") as f:
        data=json.load(f)
        
    print(f"raw data loaded for {symbol}")
    
    return data    

def transform_stock_data(data,symbol):
    #now here i the data set if you see the first block is meta deta and we dont want it so just to start with time series we explicitly mentioned to start with the time_series
    time_series = data["Time Series (Daily)"]
    print("\n--- Step 1: Raw time series keys ---")
    print(list(time_series.keys())[:3])
    
    #step 2- flatten: date becomes a column here its still nested and we have to convert the data into rows and columns 
    df = pd.DataFrame.from_dict(time_series,orient="index")
    # now this line what it does it takes the keys of the dist and convert it to rows so what happens is date is converted into rows and values that is 1 high ,2 low is converted to columns 
    df.index.name="date"
    # now thsi df.index.name will give the first column name as date and this is not into the table yet okk
    df.reset_index(inplace=True)
    # so to bring the date into the table we have to reset_index it basically pushes the date to the table
    print("\n--- Step 2: After flattening ---")
    print(df.head())
    
    df.rename(columns={
    "1. open": "open",
    "2. high": "high",
    "3. low": "low",
    "4. close": "close",
    "5. volume": "volume"
    }, inplace=True)
    
    print("\n--- step 3: After Renaming ---")
    print(df.head())
    
    #step 4 - Fix data types 
    df["open"] =df["open"].astype(float)
    df["high"] = df["high"].astype(float)
    df["low"] = df["low"].astype(float)
    df["close"] = df["close"].astype(float)
    df["volume"] = df["volume"].astype(int)
    df["date"] = pd.to_datetime(df["date"]) ##we use pandas datetime as it handles multiple date format
    print(df.dtypes)
    print(df.head())
    
    #step 5 add Symbol column 
    df["symbol"] = symbol
    print("\n--- Step 5: Final DataFrame ---")
    print(df.head())
    
    print(f"\nTransform complete. Shape: {df.shape}")
    return df
    
def save_processed_data(df, symbol):
    processed_folder = os.path.join("data", "processed")
    os.makedirs(processed_folder, exist_ok=True)
    
    file_path = os.path.join(processed_folder, f"{symbol}_processed.csv")
    df.to_csv(file_path, index=False)
    
    print(f"Processed data saved to {file_path}")
    return file_path

    
if __name__ == "__main__":
    symbol = "MSFT"
    raw_data = load_raw_data(symbol)
    df = transform_stock_data(raw_data, symbol)
    save_processed_data(df, symbol)    
    

    