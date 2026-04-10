import os
import pandas_gbq
from google.oauth2 import service_account

def upload_to_bigquery(df, project_id, dataset_table):
    """
    Envia o DataFrame para o BigQuery.
    dataset_table = 'nome_dataset.nome_tabela'
    """
    key_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    
    if not key_path or not os.path.exists(key_path):
        raise FileNotFoundError(f"Arquivo de credenciais não encontrado no caminho: {key_path}")

    credentials = service_account.Credentials.from_service_account_file(key_path)

    print(f"Iniciando upload para o BigQuery ({dataset_table})...")
    
    pandas_gbq.to_gbq(
        df,
        destination_table=dataset_table,
        project_id=project_id,
        if_exists='replace', 
        credentials=credentials
    )
    
    print("Upload concluído com sucesso!")