# Vaal Taxi Fare API

## Project Overview

Vaal Taxi Fare API is a data-driven platform designed to provide accurate taxi fare information for the Sedibeng region.

The project focuses on collecting, structuring, validating, and serving real-world taxi fare data collected from local taxi ranks and taxi associations.

The initial dataset was manually collected from taxi rank fare notices and operational information, then transformed into a structured PostgreSQL database. The system is designed to support future expansion into a full taxi information application.

---

## Problem Statement

Taxi passengers often rely on informal sources to know current taxi fares between locations. Fare changes are usually communicated through physical notices or verbal communication, making it difficult to access reliable and historical fare information.

This project creates a centralized system that stores:

- Taxi locations
- Taxi routes
- Current fares
- Fare history
- Taxi association information
- Data sources

The goal is to provide reliable taxi fare information through an API and future application.

---

# Data Collection

The data used in this project was collected from real-world taxi operations.

The initial source was:

- Taxi rank fare information
- Taxi association information
- Local route knowledge

The collected information was manually structured and entered into a PostgreSQL database.

The project does not rely on external APIs for taxi fares. The database was created from collected operational data.

---

# Technology Stack

## Backend

- Python
- FastAPI
- PostgreSQL
- Psycopg2

## Data Engineering

- ETL Pipeline
- Data extraction
- Data transformation
- Data validation
- Data loading

## Database

- PostgreSQL

## Development Tools

- Python virtual environment
- Environment variables
- Logging system

---

# Database Design

The PostgreSQL database is called: vaal_taxi_db

The database was designed to support taxi route management and fare tracking.

## Main Tables

### locations

Stores all taxi pickup and destination points.

Examples:

- Vereeniging
- Sebokeng
- Evaton
- Three Rivers
- Bedworth Park


Fields include:

- Location name
- Latitude
- Longitude
- Area type


---

### associations

Stores taxi association information.

Stores:

- Association name
- Region
- Contact information
- Address


---

### routes

Stores taxi movement between locations.

A route contains:

- Origin location
- Destination location
- Taxi association
- Distance information


Routes are directional because fares may differ depending on travel direction.


---

### fares

Stores current taxi prices.

Stores:

- Route
- Passenger type
- Fare amount
- Currency
- Effective date


---

### fare_history

Tracks historical fare changes.

Stores:

- Previous fare
- New fare
- Increase amount
- Percentage increase
- Effective date
- Source notes


This allows the system to analyse fare changes over time.


---

### data_sources

Stores where fare information was obtained.

Examples:

- Official taxi association notice
- Local taxi information


Each source has a reliability score.

---

# ETL Pipeline

The project includes an ETL pipeline responsible for processing taxi data.

Pipeline flow:
Database
|
|
Extract
|
|
Transform
|
|
Validate
|
|
Load


---

## Extract

Location:

Purpose:

Extracts taxi information from PostgreSQL.

Data extracted includes:

- Locations
- Routes
- Fares
- Fare history
- Associations
- Data sources


---

## Transform

Location:
extract.py

Purpose:

Extracts taxi information from PostgreSQL.

Data extracted includes:

- Locations
- Routes
- Fares
- Fare history
- Associations
- Data sources


---

## Transform

Location:
etl/transform.py

Purpose:

Cleans and prepares extracted data.

Operations include:

- Removing unnecessary spaces
- Standardising names
- Converting data types
- Calculating fare increases
- Preparing data for validation


---

## Validate

Location:
etl/validate.py

Purpose:

Ensures data quality before loading.

Validation checks:

- Missing locations
- Invalid coordinates
- Duplicate routes
- Invalid fares
- Incorrect fare history


---

## Load

Location:
etl/load.py

Purpose:

Loads validated data into PostgreSQL.

The loading process:

- Updates existing records
- Inserts new records
- Prevents duplicate data
- Maintains historical information


---

# ETL Pipeline Execution

The pipeline can be executed using:
python etl/run_pipeline.py


---

# Database Monitoring

The project includes a database monitoring system.

The purpose is to ensure the database remains healthy and reliable.

Monitoring components:
etl/monitoring/

health_check.py
scheduler.py


---

## Health Checks

The health monitoring system checks:

- Database connection
- Table availability
- Record counts
- Missing fares
- Data consistency


---

## Scheduled Monitoring

A scheduler automatically runs database health checks.

Development testing:


Every minute


Production configuration:


Daily scheduled checks


The scheduler records database health activity through logging.

---

# Logging System

The project uses logging to track:

- Database operations
- ETL execution
- Validation results
- Errors
- Monitoring results


Logs provide visibility into system behaviour and troubleshooting.

---

# Project Structure


vaal_taxi_proj/

│
├── .env
├── config.py
├── database.py
├── logger_config.py
├── main.py
│
├── etl/
│ ├── extract.py
│ ├── transform.py
│ ├── validate.py
│ ├── load.py
│ ├── run_pipeline.py
│ │
│ └── monitoring/
│ ├── health_check.py
│ └── scheduler.py
│
└── README.md


---

# Environment Configuration

Sensitive information is stored using environment variables.

Example:


DATABASE_HOST=
DATABASE_NAME=
DATABASE_USER=
DATABASE_PASSWORD=
DATABASE_PORT=


Credentials are not stored directly inside the application code.

---

# Current System Flow


Taxi Rank Data Collection

    |
    |

Structured PostgreSQL Database

    |
    |

ETL Processing

    |
    |

Data Validation

    |
    |

Database Monitoring

    |
    |

FastAPI Backend

    |
    |

Vaal Taxi Application


---

# Future Development

The next phase of the project is application development.

Planned features:

- REST API endpoints
- Interactive map
- Taxi fare search
- Route lookup
- User accounts
- Booking functionality
- Taxi driver information
- Admin dashboard
- Fare update management

---

# Project Goal
The goal of Vaal Taxi Fare API is to create a reliable digital platform for taxi fare information by transforming locally collected transport data into a structured, accessible, and scalable system.

