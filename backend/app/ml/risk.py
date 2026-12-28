def calculate_stock_risk(quantity, predicted_daily_demand, days_to_expiry):
    stock = max(0.0,float(quantity))
    demand = max(0.0,float(predicted_daily_demand))
    days = max(0,int(days_to_expiry))
    projected = demand * days
    surplus = max(0.0,stock-projected)
    score = round((surplus/stock)*100,1) if stock else 0.0
    if stock == 0:
        level = "No stock"
    elif days == 0:
        level,score = "Critical",100.0
    elif score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"
    else:
        level = "Low"
    return {
        "risk_score":score,"risk_level":level,
        "projected_sales_before_expiry":round(projected,2),
        "estimated_surplus":round(surplus,2),
        "method":"rule_based_surplus_ratio",
        "disclaimer":"Operational stock-at-risk score, not a calibrated probability of spoilage."
    }
