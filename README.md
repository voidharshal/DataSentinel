# 🛡️ DataSentinel: SOC-Lite Log Analysis Tool

**DataSentinel** is a lightweight Security Operations Center (SOC) simulation tool that helps detect anomalies, evaluate risk levels, and visualize suspicious activity trends using simple CSV log data.

---

## ⚙️ Features
- Rule-based risk evaluation
- CSV log analysis
- Interactive visualizations (Matplotlib)
- Risk scoring engine
- Alerting via terminal

---

## 🧩 Project Structure
DataSentinel/
│
├── src/
│ ├── data_loader.py
│ ├── rules_engine.py
│ ├── utils.py
│ ├── visualizer.py
│ └── main.py
│
├── data/
│ └── sample_logs.csv
│
├── requirements.txt
└── README.md

---

## 🧰 Installation

```bash
git clone https://github.com/<your-username>/DataSentinel.git
cd DataSentinel
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

python src/main.py

---

### **4️⃣ Add your dependencies**
Generate a `requirements.txt` so others can run your project easily:

```bash
pip freeze > requirements.txt
