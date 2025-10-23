import pandas as pd
import numpy as np

np.random.seed(42)

n = 100

data = {
    "age": np.random.randint(15000, 30000, size=n),  # age in days (~41-82 years)
    "height": np.random.randint(150, 200, size=n),   # height in cm
    "weight": np.round(np.random.uniform(50, 120, size=n), 1),  # weight in kg
    "gender": np.random.randint(1, 3, size=n),       # 1 or 2
    "ap_hi": np.random.randint(90, 180, size=n),    # systolic BP
    "ap_lo": np.random.randint(60, 120, size=n),    # diastolic BP
    "cholesterol": np.random.randint(1, 4, size=n), # 1-3
    "gluc": np.random.randint(1, 4, size=n),        # 1-3
    "smoke": np.random.randint(0, 2, size=n),       # 0 or 1
    "alco": np.random.randint(0, 2, size=n),        # 0 or 1
    "active": np.random.randint(0, 2, size=n),      # 0 or 1
    "cardio": np.random.randint(0, 2, size=n)       # 0 or 1
}

df = pd.DataFrame(data)
df.to_csv("medical_examination.csv", index=False)
print("Generated medical_examination.csv with 100 rows.")
