import psycopg2
import pandas as pd
import os 
from config import DB_HOST, DB_PORT, DB_NAME, DB_USER,DB_PASSWORD

def get_db_connection():
    conn=psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    print("Database connection establised")
    return conn

def load_to_db(symbol):
    file_path=os.path.join("data","processed",f"{symbol}_processed.csv")
    df=pd.read_csv(file_path)
    print(f"Loading {len(df)} rows for {symbol} into PostgreSQL...")
    #Connect to DB
    try:
        conn =get_db_connection()
        cursor=conn.cursor()
    
    #insert row by row 
        for _, row in df.iterrows():
            cursor.execute("""
                       insert into stock_prices
                       (date,open,high,low,close,volume,symbol)
                       values 
                        (%s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (date, symbol) DO UPDATE
                            SET open = EXCLUDED.open,
                                high = EXCLUDED.high,
                                low = EXCLUDED.low,
                                close = EXCLUDED.close,
                                volume = EXCLUDED.volume
                       """,(
                            row["date"],
                            row["open"],
                            row["high"],
                            row["low"],
                            row["close"],
                            row["volume"],
                            row["symbol"]
                       ))
        conn.commit()
        cursor.close()
        conn.close()
    
        print(f"Successfully loaded {len(df)} rows into stock_prices table")
        
    except psycopg2.OperationalError as e:
        print(f"Database connection failed: {e}")
        raise 
    
    except psycopg2.Error as e:
        conn.rollback()
        print(f"Database error: {e}")
        raise
    
    
if __name__ == "__main__":
    symbol = "MSFT"
    load_to_db(symbol)    