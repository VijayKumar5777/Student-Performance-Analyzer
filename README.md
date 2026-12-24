# Student Performance Analyzer

## Overview

A Python-based data analysis application that processes student performance records from CSV files, validates data, detects duplicate records, calculates descriptive statistics and generates automated reports.

## Features

- CSV data ingestion and validation
- Duplicate student ID detection
- Invalid record identification and removal
- Student average and pass/fail classification
- Subject-wise descriptive statistical analysis
- Topper and lowest-performing student identification
- Student record lookup
- Cleaned CSV generation
- JSON report generation
- Overwrite confirmation for existing output files

## Technologies

- Python
- CSV
- JSON
- Statistics
- pathlib

## Statistical Methods

- Arithmetic mean
- Median
- Population variance
- Population standard deviation
- Minimum and maximum

## Dataset

The project uses a synthetic student dataset containing Mathematics, Statistics, Computer Science and English marks.

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Place the input CSV file in the project directory.
4. Run:

`python main.py`

## Sample Output

See the `sample_outputs` directory for example generated reports.

## Future Improvements

- NumPy and Pandas integration
- Data visualisation
- Automated unit testing
- Database integration
