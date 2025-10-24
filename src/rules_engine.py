import pandas as pd 

RULE_WEIGHTS = {
    "multiple_failed_logins": 3,
    "off_hours_login": 3,
    "low_login_success_rate": 2,
    "high_ip_risk": 2,
    "long_session_duration": 1
}

#rule thresholds

RISK_LEVELS = {
    "Low": 0,
    "Medium": 3,
    "High": 6
}

def evaluate_session(session):
    """evaluate a single session and return risk score along with triggered values"""
    risk_score = 0
    triggered_rules = []

    #Rule 1: multiple failed logins
    if session["failed_logins"] > 3:
        risk_score = risk_score + RULE_WEIGHTS["multiple_failed_logins"] 
        triggered_rules.append("Multiple Failed Logins")

    #Rule 2: off-hours login
    if session["unusual_time_access"] == 1:
        risk_score = risk_score + RULE_WEIGHTS["off_hours_login"]
        triggered_rules.append("off-hours Login")

    #Rule 3: low login success rate
    if session["login_success_rate"] < 0.5: #50%
        risk_score = risk_score + RULE_WEIGHTS["low_login_success_rate"]
        triggered_rules.append("Low Login Success Rate")

    #Rule 4: High IP Risk
    if session["ip_reputation_score"] < 0.3: #low score means risky
        risk_score = risk_score + RULE_WEIGHTS["high_ip_risk"]
        triggered_rules.append("High IP Risk")

    #Rule 5: Long Session Duration'
    if session["session_duration"] > 2000: #in seconds 
        risk_score = risk_score + RULE_WEIGHTS["long_session_duration"]
        triggered_rules.append("Long Session Duration")

    #determine risk level based on total score
    if risk_score >= RISK_LEVELS["High"]:
        risk_level = "High"
    elif risk_score >=RISK_LEVELS["Medium"]:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return pd.Series({
        "risk_score": risk_score,
        "risk_level": risk_level,
        "triggered_rules": triggered_rules
    })

def evaluate_all_sessions(df):
    """Apply rule evaluation to the entire dataset"""
    results = df.apply(evaluate_session, axis=1)
    df = pd.concat([df, results], axis=1)
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/timestamps_correction.csv")
    df = evaluate_all_sessions(df)
    df.to_csv("data/updated_IDS_file.csv", index=False)

    print(df[["session_id", "risk_score", "risk_level", "triggered_rules"]].head())