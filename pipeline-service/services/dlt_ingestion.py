import requests
import dlt

@dlt.resource(name="customers")
def fetch_customers():
    page = 1

    while True:
        url = f"http://mock-server:5000/api/customers?page={page}&limit=5"

        response = requests.get(url)

        if response.status_code != 200:
            break

        data = response.json().get("data", [])

        if not data:
            break

        for customer in data:
            yield customer

        page += 1


def run_dlt_pipeline():
    pipeline = dlt.pipeline(
        pipeline_name="customer_pipeline",
        destination="postgres",
        dataset_name="customer_data"
    )

    load_info = pipeline.run(
        fetch_customers(),
        table_name="customers",
        write_disposition="merge",  
        primary_key="customer_id"
    )

    return load_info