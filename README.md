# 🚀 Agentic Ad Tech Optimizer

An end-to-end Big Data and Machine Learning project that simulates an AdTech platform for predicting customer conversions and generating intelligent marketing recommendations using a multi-agent architecture.

---

# 📌 Project Overview

The Agentic Ad Tech Optimizer is designed to simulate a real-world digital advertising pipeline.

The project generates synthetic advertising data, processes it using a PySpark ETL pipeline (Bronze → Silver → Gold), trains a Machine Learning model to predict user conversion, and provides business recommendations through AI agents using an interactive Streamlit dashboard.

---

# ✨ Features

- Synthetic Ad Campaign Data Generation
- Synthetic User Interaction Data Generation
- PySpark ETL Pipeline
- Bronze, Silver & Gold Data Lake Architecture
- Feature Engineering
- Random Forest Purchase Prediction Model
- SMOTE for Class Imbalance Handling
- Budget Optimization Agent
- Audience Recommendation Agent
- Purchase Prediction Agent
- Agent Orchestrator
- Interactive Streamlit Dashboard
- Grafana Business Dashboard

---

# 🏗 Architecture

```
                   Synthetic Data Generator
                           │
                           ▼
                     Raw CSV Files
                           │
                           ▼
                 Bronze Layer (Parquet)
                           │
                           ▼
                Silver Layer (Feature Engineering)
                           │
                           ▼
                 Gold Layer (Business KPIs)
                           │
          ┌────────────────┼─────────────────┐
          ▼                ▼                 ▼
   Machine Learning    Grafana        Streamlit Dashboard
          │
          ▼
   Purchase Prediction Model
          │
          ▼
      AI Agents
          │
          ▼
 Business Recommendations
```

---

# 📂 Project Structure

```
agentic-ad-tech-optimizer/

├── agents/
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── etl/
├── generators/
├── ml/
├── pages/
├── streamlit_app.py
├── requirements.txt
└── README.md
```

---

# 🛠 Technology Stack

### Programming

- Python 3

### Big Data

- Apache Spark
- PySpark

### Data Processing

- Pandas
- NumPy

### Machine Learning

- Scikit-Learn
- Random Forest Classifier
- SMOTE

### Dashboard

- Streamlit
- Grafana

### Storage

- CSV
- Parquet

---

# 📊 Dataset

### Advertisement Dataset

Contains information about advertising campaigns.

Example columns

- ad_reference_id
- campaign_id
- ad_category
- ad_type
- ad_video_length
- platform_source
- location
- impressions
- clicks
- approved_conversions
- cpc
- ad_cost
- revenue_generated
- ad_date

---

### User Dataset

Contains user interaction information.

Example columns

- user_id
- session_id
- ad_reference_id
- user_age
- user_gender
- device_type
- platform_source
- watch_duration
- hour_of_day
- user_clicked
- timestamp

Total Records

- 500,000 Users
- 1,000 Advertisements

---

# ⚙ ETL Pipeline

## Bronze Layer

- Reads Raw CSV files
- Converts them into Parquet
- Stores immutable raw data

---

## Silver Layer

- Joins User & Advertisement tables
- Performs Feature Engineering
- Creates ML-ready dataset

Generated Features

- ROAS
- CTR
- Conversion Rate
- Watch Ratio
- User Behaviour Metrics

---

## Gold Layer

Creates business-ready aggregations.

### Platform Performance

- Average ROAS
- Average CTR
- Average Conversion Rate
- Revenue
- Cost

### Demographic Performance

Grouped By

- Age
- Gender
- Device

---

# 🤖 Machine Learning

Model Used

Random Forest Classifier

Features

- user_age
- user_gender
- device_type
- user_platform_source
- ad_platform_source
- watch_duration
- hour_of_day
- user_clicked
- roas

Target

- is_converted

Techniques

- SMOTE
- Feature Engineering
- Train/Test Split
- Threshold-based Classification

---

# 🤖 AI Agents

### Budget Agent

Finds the best advertising platform based on ROAS.

---

### Audience Agent

Identifies the highest-performing audience segment.

---

### Prediction Agent

Predicts whether a user is likely to convert.

---

### Orchestrator Agent

Combines all agents and produces a final business recommendation.

---

# 📈 Dashboard

The Streamlit dashboard provides

- Purchase Prediction
- Agent Recommendations
- Business Analytics
- Interactive Visualizations

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/agentic-ad-tech-optimizer.git
```

Move into the project

```bash
cd agentic-ad-tech-optimizer
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Linux / Mac

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

Generate Data

```bash
python generators/generate_ad_table.py
python generators/generate_user_table.py
```

Run Bronze ETL

```bash
python etl/bronze_ingestion.py
```

Run Silver ETL

```bash
python etl/silver_transformation.py
```

Run Gold ETL

```bash
python etl/gold_aggregation.py
```

Export Dashboard Data

```bash
python etl/export_gold_for_dashboard.py
```

Train Machine Learning Model

```bash
python ml/train_purchase_model.py
```

Run AI Agents

```bash
python agents/orchestrator_agent.py
```

Launch Streamlit

```bash
streamlit run streamlit_app.py
```

---

# 📷 Screenshots

Add screenshots of

- Dashboard
- Purchase Prediction
- Agent Recommendation
- Analytics
- Grafana Dashboard

---

#  Future Improvements

- AWS S3 Integration
- AWS Athena
- Real-Time Kafka Streaming
- XGBoost Model
- SHAP Explainability
- Docker Deployment
- CI/CD Pipeline

---

#  Author

**Prathmesh Suryavanshi**

Big Data Analytics | Machine Learning | Data Engineering
