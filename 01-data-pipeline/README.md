# E-Commerce Data Pipeline

## Overview

A simple ETL data pipeline that ingests e-commerce order data from CSV,
validates the data, transforms it, and loads it into PostgreSQL.

## Architecture

CSV Source
   ↓
Python / ETL
   ↓
Staging Table
   ↓
Data Validation
   ↓
SQL Transformation
   ↓
Production Table
   ↓
Analytics

## Technologies

- Python
- PostgreSQL
- Docker
- SQL
- Pandas
- SQLAlchemy
- Git & GitHub

## Pipeline Flow

1. Read order data from CSV.
2. Load raw data into `staging_orders`.
3. Validate the staging data.
4. Transform the data.
5. Calculate revenue using:

   `revenue = quantity × price`

6. Load transformed data into `orders`.
7. Use PostgreSQL UPSERT to prevent duplicate records.

## Database Tables

### staging_orders

Contains data received from the source.

### orders

Contains validated and transformed production data.

## Key Data Engineering Concepts

- ETL
- Data validation
- Staging layer
- Data transformation
- Idempotency
- UPSERT
- PostgreSQL
- Docker