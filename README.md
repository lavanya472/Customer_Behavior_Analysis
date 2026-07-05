# Customer Behavior Analysis

## Project Overview

This project analyzes customer behavior using Python. It uses customer information such as age, gender, annual income, and spending score to generate insights and visualizations.

## Objectives

* Load customer data from a CSV file.
* Analyze customer demographics.
* Check for missing values.
* Calculate summary statistics.
* Identify the highest spending customer.
* Compare average spending scores by gender.
* Create visualizations for customer behavior.

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

## Project Structure

```
Customer_Behavior_Analysis/
│
├── data/
│   └── customer_data.csv
├── images/
│   ├── age_distribution.png
│   ├── gender_distribution.png
│   ├── spending_score.png
│   └── correlation.png
├── customer_analysis.py
├── requirements.txt
└── README.md
```

## Features

* Reads customer data from a CSV file.
* Displays dataset information.
* Generates summary statistics.
* Checks for missing values.
* Calculates average spending score by gender.
* Finds the customer with the highest spending score.
* Creates and saves visualizations.

## Visualizations

* Age Distribution
* Gender Distribution
* Income vs Spending Score
* Correlation Heatmap

## How to Run

1. Install the required libraries:

```
pip install -r requirements.txt
```

2. Run the program:

```
python3 customer_analysis.py
```

## Output

The project prints customer insights in the terminal and saves all graphs inside the `images` folder.

## Author

Lavanyasudha Mullapudi
