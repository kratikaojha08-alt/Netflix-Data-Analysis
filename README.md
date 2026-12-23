# 🎬 Netflix Data Analysis Project

A complete data analysis project on a Netflix catalog dataset containing **8,790 titles**, developed as part of the **Data Analysis Using Python Internship at Auspify Technologies**.

**Author:** Kratika Ojha  
**Internship Domain:** Data Analysis Using Python

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook

## 📂 Project Structure

```text
auspify_internship/
│
├── dataset/
│   ├── Dataset.csv
│   └── Netflix_Cleaned.csv
│
├── screenshots/
│
├── task_1_data_cleaning/
│   └── Netflix_Cleaning.ipynb
│
├── task_2_content_analysis/
│   └── Netflix_Content_Analysis.ipynb
│
├── task_3_country_analysis/
│   └── Netflix_Country_Analysis.ipynb
│
├── task_4_release_year_analysis/
│   └── Netflix_Release_Year_Analysis.ipynb
│
├── task_5_rating_genre_analysis/
│   └── Netflix_Rating_Genre_Analysis.ipynb
│
├── task_6_business_insights/
│   ├── Netflix_Business_Insights_Report.ipynb
│   ├── app.py
│   └── Dashboard Images
│
└── README.md
```

## 📊 Tasks Completed

| Task | Description |
|---|---|
| Task 1 | Netflix Data Cleaning & Preparation |
| Task 2 | Content Type Analysis Dashboard |
| Task 3 | Country-Wise Netflix Content Analysis |
| Task 4 | Trend Analysis by Release Year |
| Task 5 | Content Rating & Genre Analysis |
| Task 6 | Netflix Business Insights Report & Interactive Dashboard |

## 🔍 Key Business Insights

- The dataset contains **8,790 titles**.
- Movies: **6,126 (69.69%)**.
- TV Shows: **2,664 (30.31%)**.
- The United States has the highest number of country-wise content listings.
- International Movies is the most represented genre.
- TV-MA is the most common content rating.
- 2018 is the most productive release year in the dataset.

## 📈 Dashboards Developed

### 1. Matplotlib Dashboard
Created a static business insights dashboard containing:
- Total content KPIs
- Top content-producing countries
- Content rating distribution
- Popular genres
- Decade-wise content analysis

### 2. Interactive Streamlit Dashboard
Developed an interactive Netflix-themed dashboard using Streamlit and Plotly.

Dashboard features include:
- Content overview and KPI cards
- Country-wise content analysis and world map
- Genre analysis and visualizations
- Content rating analysis
- Release year trends
- Interactive filters and title exploration

## 🚀 How to Run the Streamlit Dashboard

**Step 1: Install required libraries**

```bash
pip install pandas numpy matplotlib streamlit plotly
```

**Step 2: Navigate to the Task 6 folder**

```bash
cd task_6_business_insights
```

**Step 3: Run the dashboard**

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 📸 Screenshots

Screenshots of the analysis, visualizations, and interactive dashboard are available in the `screenshots` folder.

## 🎯 Project Outcome

This project demonstrates the use of Python for data cleaning, exploratory data analysis, data visualization, and business insights generation.

It also showcases the development of an interactive dashboard to explore Netflix content data in a user-friendly way.

## 🙏 Acknowledgement

I would like to thank **Auspify Technologies** for providing this internship opportunity and the opportunity to work on practical data analysis tasks.