import random
import pandas as pd

def calculate_risk(age, pm2_5, has_asthma, has_heart, activity):
    # Base risk from PM2.5
    if pm2_5 <= 30:
        risk = 0
    elif pm2_5 <= 60:
        risk = 1
    elif pm2_5 <= 90:
        risk = 2
    else:
        risk = 3

    # Risk modifiers
    if age >= 60:
        risk += 1
    if has_asthma == 1:
        risk += 1
    if has_heart == 1:
        risk += 1
    if activity == 2:
        risk += 1

    return min(risk, 3)


records = []

for _ in range(1000):   # generate 1000 people
    age = random.randint(10, 80)
    pm2_5 = random.uniform(10, 150)
    pm10 = pm2_5 + random.uniform(10, 50)

    if pm2_5 <= 30:
        aqi = 1
    elif pm2_5 <= 60:
        aqi = 2
    elif pm2_5 <= 90:
        aqi = 3
    elif pm2_5 <= 120:
        aqi = 4
    else:
        aqi = 5

    has_asthma = random.choice([0, 1])
    has_heart = random.choice([0, 1])
    activity = random.choice([0, 1, 2])

    risk = calculate_risk(age, pm2_5, has_asthma, has_heart, activity)

    records.append([
        age, pm2_5, pm10, aqi,
        has_asthma, has_heart,
        activity, risk
    ])

df = pd.DataFrame(records, columns=[
    "age", "pm2_5", "pm10", "aqi",
    "has_asthma", "has_heart_disease",
    "activity_level", "risk"
])

df.to_csv("training_data.csv", index=False)

print("✅ Dataset generated: training_data.csv")
