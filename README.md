# Crime Pulse

## Overview

Crime Pulse is a data analytics project that explores crime trends across Calgary using historical crime data from the Calgary Police Service.

The project uses Python for data preprocessing, PostgreSQL for data storage, and SQL for exploratory data analysis.

**Project Status:** In Progress — Data preprocessing, PostgreSQL integration, and SQL analysis completed. Power BI dashboard planned for the next phase.

## Technologies

- Python 3.12
- Pandas
- Openpyxl
- PostgreSQL 17
- SQLAlchemy
- Psycopg

## Dataset

The dataset contains 73,482 community crime records covering 2020 through the third quarter of 2026.

Source: [Calgary Police Service - Community Safety Data](https://www.calgarypolice.ca/content/dam/police/documents/statistics/Community-Safety-Data-2020-Q3-2026.xlsx)

## Features

- Data exploration, cleaning, validation, and transformation.
- Python to PostgreSQL data integration.
- SQL analysis of annual and monthly crime trends, crime categories, communities, and police districts.
- Year over year percentage change analysis.

## Installation

Create a virtual environment and install dependencies:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Download the dataset and place it in the `data/` directory.

Install and start PostgreSQL, then run:

```bash
createdb crime_pulse
python main.py
psql -d crime_pulse -f analysis.sql
```

The Python script is designed for an initial import and will not overwrite an existing table.

## Future Improvements

- Interactive Power BI dashboard.
- Geographic crime visualizations.
- Population-adjusted crime rates.
- Automated dataset updates.

