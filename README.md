# DQGuardian
## Production-Grade Data Quality & Drift Detection Framework


DQGuardian is a modular Python framework designed for automated data quality validation, rule-based integrity checks, statistical drift detection, and professional HTML reporting for analytics and machine learning pipelines.

The project was engineered to simulate real-world data reliability systems commonly used in analytics engineering, MLOps, and production monitoring environments.

---

# Key Features

- Automated missing value detection
- Duplicate detection engine
- Rule-based validation framework
- Statistical drift detection using:
  - Kolmogorov–Smirnov Test (KS Test)
  - Population Stability Index (PSI)
- Executive summary generation
- Professional HTML reporting
- Modular package architecture
- Streamlit-ready monitoring workflow
- Configurable drift severity scoring
- Alert-ready monitoring pipeline

---

# 🏗️ System Architecture

```text
Raw Dataset
     ↓
Data Quality Engine
     ↓
Rule Validation Engine
     ↓
Drift Detection Engine
     ↓
Reporting Layer
     ↓
HTML Dashboard / Alerts
```

---

# 📂 Project Structure

```text
DQGuardian/
│
├── dqguardian/
│   ├── core/
│   ├── rules/
│   ├── drift/
│   ├── reporting/
│   └── utils/
│
├── notebooks/
├── reports/
├── data/
│
├── app.py
├── demo.py
├── setup.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

# 📦 Installation

```bash
pip install dqguardian-niraj
```

---

# ⚡ Quick Start

```python
import pandas as pd

from dqguardian.core.data_quality import DataQuality

df = pd.read_csv("creditcard.csv")

dq = DataQuality(df)

missing_report = dq.check_missing()

print(missing_report.head())
```

---

# 📊 Drift Detection

DQGuardian includes statistical drift monitoring using:

## KS Test
Used for distribution comparison between baseline and production datasets.

## PSI (Population Stability Index)
Industry-standard drift scoring mechanism widely used in risk analytics and ML monitoring systems.

---

# 📄 HTML Reporting

The framework automatically generates professional HTML reports including:

- Executive summaries
- Validation metrics
- Rule failures
- Drift summaries
- Severity indicators
- Visualization charts

# 🌊 Production Monitoring Concepts

The framework simulates several real-world analytics engineering workflows:

- Production data monitoring
- Data reliability validation
- Drift detection pipelines
- Alert-oriented validation systems
- Monitoring-ready reporting architecture

---

# 🧠 Future Improvements

- Real-time monitoring
- Slack / Email alerts
- Database connectors
- CI/CD integration
- ML model monitoring
- Cloud deployment
- Interactive Streamlit dashboard

---

# 🛠️ Tech Stack

- Python
- pandas
- NumPy
- SciPy
- Matplotlib
- Jinja2
- Streamlit

---

# 👨‍💻 Author

Niraj Karande


# 📜 License

MIT License
