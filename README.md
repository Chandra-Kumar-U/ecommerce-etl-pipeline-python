# E-Commerce ETL Pipeline 

## Project Overview
A Python ETL pipeline that extracts e-commerce data from a PostgreSQL
source database, applies transformations using temp tables and loads
the final data into a destination table. This project simulates a
real world Redshift ETL pipeline.

## Tech Stack
- **Language:** Python
- **Database:** PostgreSQL
- **Tool:** pgAdmin 4, VS Code
- **Dependencies:** See `requirements.txt`

## Project Structure
```
├── ecommerce.py               # Main ETL pipeline script
├── data/
│   ├── customers.csv          # Source customers data
│   ├── products.csv           # Source products data
│   └── orders.csv             # Source orders data
├── config.py                  # Database configuration
├── README.md                  # Project documentation
├── requirements.txt           # Project dependencies
└── LICENSE
```

## Dataset
Custom e-commerce dataset with 3 related tables:
- **Customers** — 20 customer records with city, age and gender
- **Products** — 20 products across electronics, clothing, beauty and more
- **Orders** — 30 orders linking customers and products

## ETL Pipeline

### Extract
- Connects to PostgreSQL source database
- Reads from customers, products and orders tables

### Transform
Three temp tables created with business logic:

| Temp Table | Transformation |
|------------|---------------|
| temp_customers | age_group: Young (18-25), Mid (26-35), Senior (36+) |
| temp_products | price_category: Budget, Mid-Range, Premium |
| temp_orders | order_flag: Completed, In-Progress, Pending |

### Load
- All temp tables joined into temp_final
- Final data loaded into destination table with loaded_at timestamp

## Output Table
| Table | Description |
|-------|-------------|
| final_order_report | Complete order report with all transformations applied |

## How to Run
1. Install PostgreSQL and pgAdmin 4
2. Create a database called `ecommerce_source`
3. Import CSV files from `data/` folder into PostgreSQL
4. Update `config.py` with your PostgreSQL credentials
5. Install dependencies: `pip install -r requirements.txt`
6. Run the pipeline: `python src/etl_pipeline.py`

## Key Insights
- Electronics is the highest selling category
- Credit Card and UPI are the most used payment methods
- Premium products have higher average order values