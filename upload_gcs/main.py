import os
import pandas as pd
from google.cloud import bigquery

# load csv file from GCS to bigquery using cloud function




def csv_to_bq(event, context):
    bq_client = bigquery.Client()
    bucket = event['bucket']
    file_name = event['name']
    
    if not file_name.endswith('.csv'):
        print(f"Skipped non-CSV file: {file_name}")
        return

    project_id = "user-behaviour-proj"
    dataset_id = "user_spending_staging"
    table_name = file_name.split('.')[0].replace('/', '_')
    table_id = f"{project_id}.{dataset_id}.{table_name}"

    uri = f"gs://{bucket}/{file_name}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        autodetect=True,
        skip_leading_rows=1
    )

    load_job = bq_client.load_table_from_uri(uri, table_id, job_config=job_config)
    load_job.result()

    print(f"✅ Loaded {load_job.output_rows} rows from {uri} into {table_id}")
