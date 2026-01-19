def check_alerts(temp, humidity):
    alerts = []

    if temp > 40:
        alerts.append("🔥 Extreme Heat Alert!")
    if temp < 5:
        alerts.append("❄️ Cold Wave Alert!")
    if humidity > 80:
        alerts.append("💧 High Humidity Warning!")

    return alerts
