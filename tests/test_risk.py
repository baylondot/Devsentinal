from backend.app.ml.risk import calculate_stock_risk

def test_surplus_calculation():
    result = calculate_stock_risk(20,2,3)
    assert result["estimated_surplus"] == 14
    assert result["risk_score"] == 70

def test_expired_today_is_critical():
    result = calculate_stock_risk(5,1,0)
    assert result["risk_level"] == "Critical"
    assert result["risk_score"] == 100

def test_zero_stock():
    result = calculate_stock_risk(0,2,3)
    assert result["risk_level"] == "No stock"
    assert result["risk_score"] == 0
