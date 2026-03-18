from Extract.fetch_data import fetch_stock_data,save_raw_data
from transform.clean_data import load_raw_data,transform_stock_data,save_processed_data
from load.load_to_db import load_to_db

def run_pipeline(symbol):
    print(f"\n{'='*50}")
    print(f"   ETL PIPELINE STARTED FOR {symbol}")
    print(f"\n{'='*50}")
    
    
    try:
        print("Step 1:Extracting...")
        data=fetch_stock_data(symbol)
        save_raw_data(data,symbol)
        
        
        print("\n Step 2: Transforming...")
        raw_data=load_raw_data(symbol)
        df = transform_stock_data(raw_data,symbol)
        save_processed_data(df,symbol)
        
        
        print("\n Step 3: Loading...")
        load_to_db(symbol)
        
        print(f"\n{'='*50}")
        print(f"  PIPELINE COMPLETE FOR {symbol}")
        print(f"{'='*50}\n")
     
    except Exception as e:
        print(f"\n{'='*50}")
        print(f"  PIPELINE FAILED FOR {symbol}")
        print(f"  Error: {e}")
        print(f"{'='*50}\n")
        raise   
    

if __name__=="__main__":
    symbol ="MSFT"
    run_pipeline(symbol)    