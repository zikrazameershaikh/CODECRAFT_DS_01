# CODECRAFT_DS_01 - Population Visualization

## About the Project
This project visualizes the total population distribution using data from the World Bank (via an open dataset link).

## Dataset
Source: [World Bank - Total Population](https://data.worldbank.org/indicator/SP.POP.TOTL)  
Used sample data from: [https://raw.githubusercontent.com/datasets/population/master/data/population.csv](https://raw.githubusercontent.com/datasets/population/master/data/population.csv)

## Steps
1. Loaded dataset directly from the URL.
2. Filtered for the year 2022.
3. Displayed top 10 countries by population.
4. Created and saved a bar chart.

## Libraries Used
- pandas  
- matplotlib  
- requests  

## How to Run
```bash
pip install -r requirements.txt
python script/population_chart.py

Output
A bar chart showing the top 10 most populated countries of 2022.

Author
Zikra Shaikh

