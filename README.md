# Supplier Performance Analysis and Ranking System
**Data Analytics | Python | Supply Chain Analytics**
## 1. Project Overview
The Supplier Performance Analysis and Ranking System is a data analytics project designed to evaluate and rank suppliers based on three key performance indicators: delivery reliability, product quality, and pricing.
The project combines data preprocessing, Exploratory Data Analysis (EDA), weighted composite scoring, and rule-based recommendations to identify high-performing suppliers and support data-driven procurement decisions.
## 2. Project Objectives
- Evaluate supplier performance across multiple categories.
- Analyze delivery reliability, quality defect rates, and average unit prices.
- Develop a weighted scoring model to calculate supplier performance scores.
- Rank suppliers based on their overall performance.
- Identify procurement risks and improvement opportunities.
- Generate category-wise sourcing recommendations.
## 3. Technology Stack
| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Data preprocessing |
| Flask | Backend API development |
## 4. Dataset Description
The project uses a synthetic supplier performance dataset containing **32 suppliers across 5 categories**.
Each record includes:
- Supplier ID
- Supplier Category
- Delivery Reliability (%)
- Quality Defect Rate (%)
- Average Unit Price
- Lead Time (Days)
- Order Volume
The dataset represents structured procurement information modeled on typical ERP and supplier management records.
## 5. Methodology
1. **Data Collection:** Load supplier performance data from a CSV file.
2. **Data Preprocessing:** Handle missing values and encode categorical variables.
3. **Data Transformation:** Apply Min-Max normalization to performance metrics.
4. **Exploratory Data Analysis:** Analyze distributions, correlations, and category-wise performance.
5. **Supplier Scoring:** Calculate weighted composite performance scores.
6. **Supplier Ranking:** Rank suppliers based on their composite scores.
7. **Recommendation Generation:** Generate category-wise procurement recommendations.
8. **Visualization:** Present findings through statistical charts and graphs.
## 6. Supplier Scoring Model
A weighted composite scoring model is implemented to evaluate supplier performance.
| Evaluation Metric | Weight |
|---|---:|
| Delivery Reliability | 40% |
| Quality (Inverse Defect Rate) | 35% |
| Price (Inverse Unit Price) | 25% |
**Composite Score Formula**
```python
Composite Score = (
    0.40 * Normalized Delivery Reliability +
    0.35 * Normalized Quality +
    0.25 * Normalized Price
) * 100
```
A higher composite score indicates better overall supplier performance.
## 7. Exploratory Data Analysis
The project includes the following visualizations:
- **Supplier Ranking:** Comparison of composite performance scores among the top 12 suppliers.
- **Delivery vs. Quality:** Scatter plot examining the relationship between delivery reliability and defect rates.
- **Price Distribution:** Box plot comparing average unit prices across supplier categories.
- **Category-wise Performance:** Comparison of average supplier scores and sourcing recommendations.
## 8. Key Findings
The analysis produced the following insights:
- Evaluated 32 suppliers across 5 categories.
- Overall average composite score: **58.3/100**.
- Approximately 31% of suppliers achieved scores of 70 or above.
- Approximately 28% of suppliers scored below 50.
- Delivery reliability and quality defect rate showed almost no correlation (r = 0.01).
- Average unit price showed a moderate negative correlation with composite score (r = -0.47).
- Office Supplies presented an opportunity for supplier consolidation.
- Packaging Materials showed single-source dependency risk, indicating a need for diversification.
## 9. Recommendation Engine
A rule-based recommendation engine generates sourcing strategies based on supplier performance and category-level analysis.
| Recommendation | Description |
|---|---|
| Consolidate | Retain the top-performing suppliers. |
| Diversify | Reduce dependency on a single supplier. |
| Maintain | Continue with the existing supplier base. |
## 10. Project Structure
```text
BA-project/
│
├── supplier_data.csv
├── preprocessing.py
├── scoring.py
├── visualization.py
├── main.py
├── app.py
├── requirements.txt
└── README.md
```
## 11. Installation and Execution
**Step 1: Clone the repository**
```bash
git clone https://github.com/Asadenji/BA-project.git
```
**Step 2: Navigate to the project directory**
```bash
cd BA-project
```
**Step 3: Install dependencies**
```bash
pip install -r requirements.txt
```
**Step 4: Execute the project**
```bash
python main.py
```
## 12. Future Enhancements
- Integrate real-world procurement datasets.
- Implement advanced multi-criteria decision-making techniques such as TOPSIS and AHP.
- Develop interactive dashboards for supplier performance monitoring.
- Integrate real-time procurement and ERP data.
- Implement anomaly detection to identify sudden performance changes.
- Extend the recommendation engine with cost and risk analysis.
## 13. Author
**Gokulram**

B.Tech – Artificial Intelligence and Data Science

GitHub: [Asadenji](https://github.com/Asadenji)
---
*Developed as a Data Analytics Mini Project to demonstrate data preprocessing, exploratory data analysis, statistical analysis, supplier ranking, and data-driven decision-making.*
