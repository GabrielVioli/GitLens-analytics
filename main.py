from Src.Service import prepare_dataframe
from Src.Loader import upload_to_bigquery 
from dotenv import load_dotenv
import os

load_dotenv()

PROJECT_ID = "keen-answer-480515-i4"
DATASET_NAME = "github_data" 
TABLE_NAME = "commits_analytics"
DESTINATION = f"{DATASET_NAME}.{TABLE_NAME}"

def run_etl():
    print("Starting Data Pipeline...")
    
    try:
        df = prepare_dataframe()
        df_sorted = df.sort_values(by='total_commits', ascending=False)
        
        print("\n--- Local Preview ---")
        print(df_sorted.head())
        print("---------------------\n")
        
        upload_to_bigquery(df_sorted, PROJECT_ID, DESTINATION)
        
        print("\nProcess finished! Now go to Looker Studio.")
        
    except Exception as e:
        print(f"Critical Error: {e}")

if __name__ == "__main__":
    run_etl()