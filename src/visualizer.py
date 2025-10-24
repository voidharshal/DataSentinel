import pandas as pd  
import matplotlib.pyplot as plt 
import seaborn as sns
from datetime import datetime

df = pd.read_csv("data/updated_IDS_file.csv", parse_dates=['timestamp'])

#calculate KPIs
total_sessions = len(df)
high_risk_sessions = len(df[df['risk_level']=="High"])
avg_login_success = df['login_success_rate'].mean()
unusual_time_percent = df['unusual_time_access'].mean()*100

#trend graph - plotting risk score over time
plt.figure(figsize=(12,6))
df['timestamp'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('timestamp')
sns.lineplot(x='timestamp', y='risk_score', data=df)
plt.title("Risk Score Trend Over Time")
plt.xlabel("Time")
plt.ylabel("Risk Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#donut chart for top triggered rules
rules_series = df['triggered_rules'].explode()
top_rules = rules_series.value_counts().head(5)

plt.figure(figsize=(6,6))
plt.pie(top_rules, labels=top_rules.index, autopct='%1.1f%%', startangle=90, wedgeprops=dict(width=0.4))
plt.title("Top Triggered Rules")
plt.show()

#bar chart for sessions by risk level
risk_counts = df['risk_level'].value_counts()
sns.barplot(x=risk_counts.index, y=risk_counts.values)
plt.title("Sessions by Risk Level")
plt.ylabel("Number of Sessions")
plt.show()

#recent alerts
alerts = df[df['risk_level']=='High'].sort_values('timestamp', ascending=False)
print("===Live Alert Feed===")
for index, row in alerts.head(10).iterrows():
    print(f"[{row['timestamp']}] {row['session_id']} - Risk Score: {row['risk_score']} - Rules: {row['triggered_rules']}")



