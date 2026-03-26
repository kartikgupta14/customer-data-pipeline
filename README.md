#  Customer Data Pipeline (Flask + FastAPI + PostgreSQL + dlt)

##  Overview

This project implements a complete backend data pipeline system that:

* Serves mock customer data via a Flask API
* Ingests data using a FastAPI service
* Loads data into PostgreSQL using **dlt**
* Exposes APIs to query stored data

---

##  Architecture

```
Flask (Mock API) → dlt Pipeline → PostgreSQL → FastAPI (API Layer)
```

---

## Tech Stack

* **Flask** – Mock API server
* **FastAPI** – Backend service
* **PostgreSQL** – Database
* **dlt** – Data ingestion pipeline
* **Docker & Docker Compose** – Containerization
* **SQLAlchemy** – ORM for querying

---

##  Project Structure

```
backend-project/
│
├── mock-server/
│   ├── app.py
│   ├── customers.json
│   ├── requirements.txt
│   └── Dockerfile
│
├── pipeline-service/
│   ├── main.py
│   ├── database.py
│   ├── models/
│   │   └── customer.py
│   ├── services/
│   │   ├── ingestion.py          # manual ingestion (for reference)
│   │   └── dlt_ingestion.py      # final ingestion using dlt
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dlt/
│       └── secrets.toml
│
├── docker-compose.yml
└── README.md
```

---

##  Setup Instructions

###  1. Clone the repository

```bash
git clone <your-repo-url>
cd backend-project
```

---

###  2. Run using Docker

```bash
docker-compose down -v
docker-compose up --build
```

---

###  3. Services will run on:

| Service             | URL                        |
| ------------------- | -------------------------- |
| Mock Server (Flask) | http://localhost:5000      |
| FastAPI Docs        | http://localhost:8000/docs |
| PostgreSQL          | localhost:5432             |

---

## API Endpoints

###  1. Health Check

```
GET /api/health
```

---

###  2. Ingest Data (IMPORTANT FIRST STEP)

```
POST /api/ingest
```

 This will:

* Fetch data from Flask API
* Load into PostgreSQL using dlt
* Create schema and tables automatically

---

###  3. Get Customers (Paginated)

```
GET /api/customers?page=1&limit=10
```

---

###  4. Get Customer by ID

```
GET /api/customers/{customer_id}
```

---

## Important Notes

* You must call **`POST /api/ingest` first** before fetching data
* dlt stores data in schema:

```
customer_data.customers
```

* SQLAlchemy is configured to read from this schema

---

##  Data Flow

1. Flask serves paginated customer data
2. dlt extracts and loads data into PostgreSQL
3. FastAPI queries database and returns results

---

## Design Decisions

* Used **dlt** for ingestion to handle:

  * Schema creation
  * Data loading
  * Upserts
* Separated ingestion and API layers
* Used Docker for consistent environment

---

## Testing Flow

```bash
1. Start containers
2. Open http://localhost:8000/docs
3. Run POST /api/ingest
4. Run GET /api/customers
```