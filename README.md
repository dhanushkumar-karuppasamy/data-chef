# 🧩 Data Chef — Clean & Cook Your Dataset

### 📅 Project Duration: October 13 – October 15, 2025  
**Author:** Dhanush Kumar Karuppasamy  
**Platform:** Windows 10 + VS Code + Jupyter Notebook  
**Status:** ✅ Completed  

---

## 🍳 Project Overview
**Data Chef** is a beginner-friendly data preprocessing project designed to teach you how to clean, preprocess, and visualize real-world messy data.  
The goal is to “cook” raw data into a structured, analysis-ready format — just like a chef preparing ingredients before the main dish.

Through this project, you’ll learn the **end-to-end data cleaning process**, including:
- Handling missing values 🧼  
- Removing duplicates 🔁  
- Encoding categorical variables 🏷️  
- Normalizing numeric features 📊  
- Generating visual insights through EDA 📈  

---

## 🎯 Objective
To learn and practice data cleaning, transformation, and exploratory data analysis (EDA) using Python libraries.

---

## 🚀 Key Features
- Load and inspect raw data  
- Detect and handle missing values  
- Remove duplicate entries  
- Visualize data distributions and relationships  
- Export cleaned data and EDA report  

---

## 🧠 Skills & Concepts Covered
- Exploratory Data Analysis (EDA)  
- Data Cleaning & Preprocessing  
- Data Visualization  
- Feature Engineering (basics)  
- Reproducible Python workflows  

---

## 🧰 Libraries Used

| Library | Purpose |
|----------|----------|
| **pandas** | Data manipulation and cleaning |
| **numpy** | Numerical operations |
| **matplotlib** | Static visualizations (bar, scatter, histograms) |
| **seaborn** | Stylish, statistical visualizations |
| **plotly** *(optional)* | Interactive EDA charts |
| **os / sys** | File management and paths |
| **warnings** | To handle unnecessary runtime warnings |

---

## 📂 Project Structure

DataChef/
│
├── data/
│ └── raw_dataset.csv
│
├── notebooks/
│ └── eda.ipynb
│
├── scripts/
│ └── data_cleaning_pipeline.py
│
├── outputs/
│ ├── cleaned_dataset.csv
│ └── eda_report.html
│
├── README.md
└── requirements.txt



---

## 📘 How It Works

1. **Load the dataset**
   - Place your raw file (e.g., `raw_dataset.csv`) in the `/data` folder.
   - The notebook/script automatically loads it using `pandas.read_csv()`.

2. **EDA Notebook (`eda.ipynb`)**
   - Explore dataset shape, info, and summary statistics.
   - Identify missing values and correlations.
   - Visualize distributions with `matplotlib` and `seaborn`.
   - Export results as `eda_report.html`.

3. **Data Cleaning Pipeline**
   - Handle missing values and duplicates.
   - Normalize columns.
   - Encode categorical variables.
   - Save cleaned output as `/outputs/cleaned_dataset.csv`.

---

## 🧾 requirements.txt

pandas
numpy
matplotlib
seaborn
plotly
jupyter



---

## 🏁 Project Outcome

✅ EDA Completed Successfully  
✅ Cleaned dataset generated  
✅ Visual report exported  

### **Final Results**
- **Rows:** 1000  
- **Columns:** 8  
- **Cleaned File:** `outputs/cleaned_dataset.csv`  
- **EDA Report:** `outputs/eda_report.html`

---

## 📚 Learnings & Reflection

Through this project, I learned:
- The importance of data cleaning before ML modeling.
- How to identify and handle outliers and missing data.
- How to visualize trends and correlations.
- How to document a data project professionally for GitHub.

This project built a strong foundation for future ML and Data Science tasks.

---

## 🏷️ GitHub Repository Metadata

**Repository Name:** `data-chef`  
**Description:** 🧩 Data Chef — Learn to clean, preprocess, and visualize real-world datasets using Python (Pandas, NumPy, Seaborn, Matplotlib).  
**Topics:**  
`data-cleaning` `eda` `python` `pandas` `numpy` `matplotlib` `seaborn` `data-science` `data-preprocessing` `data-visualization` `exploratory-data-analysis`

---

## 💡 Next Step (Optional Enhancement Ideas)
- Build a **streamlit dashboard** to visualize data cleaning steps interactively.  
- Automate EDA generation with libraries like `sweetviz` or `pandas-profiling`.  
- Try with different datasets (movies, sales, sensor data, etc.).  

---

### 📜 License
This project is open-source for educational purposes.  
Developed by **Dhanush Kumar Karuppasamy (2025)**.
