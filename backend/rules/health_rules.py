def generate_health_advice(risk, has_asthma, has_heart, activity):
    advice = []

    if risk >= 2:
        advice.append("Avoid outdoor activities today.")
        advice.append("Keep windows closed and stay indoors.")

    if has_asthma:
        advice.append("Carry inhaler and avoid polluted areas.")

    if has_heart:
        advice.append("Avoid physical exertion and monitor symptoms.")

    if activity == 2 and risk >= 1:
        advice.append("Reduce outdoor exercise intensity.")

    if risk == 0:
        advice.append("Air quality is safe for normal activities.")

    return advice
