# 🚚 AI-Powered Logistics & Delivery Intelligence

## 📌 Project Overview

AI-Powered Logistics & Delivery Intelligence is an end-to-end Data Analytics and Machine Learning project designed to analyze delivery performance, identify inefficient routes, predict delivery delays, and identify high-risk deliveries.

The project combines **Python, SQL, Machine Learning, and Power BI** to transform logistics data into actionable business insights.

---

## 🎯 Business Problem

Logistics companies face challenges such as:

- Unexpected delivery delays
- Traffic-related delivery issues
- Weather-related delays
- Inefficient routes
- Poor vehicle utilization
- High-risk deliveries
- Increased fuel costs

This project uses historical delivery data and AI-based prediction to identify these problems before they significantly impact operations.

---

## 🎯 Project Objectives

- Analyze delivery performance
- Clean and prepare logistics data
- Perform Exploratory Data Analysis (EDA)
- Identify major factors causing delivery delays
- Analyze route efficiency
- Analyze traffic and weather impact
- Predict delivery delays using Machine Learning
- Calculate AI-based delay probability
- Classify deliveries into risk levels
- Recommend actions for high-risk deliveries
- Build an interactive Power BI dashboard

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing & Machine Learning |
| Pandas | Data cleaning & analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| SQL | Logistics & route analysis |
| MySQL | Database analysis |
| Power BI | Interactive dashboard |
| Git & GitHub | Version control |

---

## 📊 Dataset

The project uses a simulated logistics dataset containing **10,000 delivery records**.

### Important Columns

- Delivery_ID
- Order_Date
- Warehouse
- Customer_Location
- Distance_KM
- Traffic_Level
- Weather
- Vehicle_Type
- Driver_ID
- Delivery_Priority
- Estimated_Time_Min
- Actual_Time_Min
- Fuel_Cost
- Delivery_Status

---

## 🧹 Data Cleaning & Feature Engineering

The data preprocessing pipeline includes:

- Date conversion
- Missing-value checking
- Duplicate checking
- Data validation
- Delay calculation
- Delay flag creation
- Route efficiency calculation
- Delay percentage calculation
- Month extraction
- Day-of-week extraction
- Weekend identification
- Week number extraction

### Engineered Features

```text
Delay_Minutes
Delay_Flag
Order_Month
Order_Month_Name
Day_of_Week
Day_Number
Week_Number
Is_Weekend
Route_Efficiency
Delay_Percentage