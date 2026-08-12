import os
from dotenv import load_dotenv
from google.cloud import bigquery
from supabase import create_client

# Load .env
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Connect to Supabase
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Connect to BigQuery
bq_client = bigquery.Client()

# Get data from BigQuery
query = """
SELECT
    order_id,
    customer,
    product,
    amount,
    status
FROM `gcp-supabase-demo.sales_data.sales`
"""

rows = bq_client.query(query).result()

# Convert BigQuery rows to Supabase format
data = []

for row in rows:
    data.append({
        "order_id": row.order_id,
        "customer": row.customer,
        "product": row.product,
        "amount": float(row.amount),
        "status": row.status
    })

# Insert into Supabase
if data:
    response = supabase.table("sales").upsert(
    data,
    on_conflict="order_id"
).execute()
    print("✅ Data successfully transferred to Supabase!")
    print(f"Rows inserted: {len(data)}")
else:
    print("⚠️ No data found in BigQuery.")