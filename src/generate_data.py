# -*- coding: utf-8 -*-
"""
باز‌تولید داده‌های مصنوعی پروژه تخصیص بودجه تبلیغات
مدل مولد: y = beta*x/(K+x) + epsilon
بذر تصادفی: 20261207
نیازمندی‌ها: numpy, pandas, scipy
"""
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import least_squares

SEED = 20261207
rng = np.random.default_rng(SEED)

channels = [
    ("Social Media", "شبکه‌های اجتماعی", 1200.0, 3500.0),
    ("Search Engine", "تبلیغات موتورهای جست‌وجو", 1500.0, 3000.0),
    ("Display Advertising", "تبلیغات نمایشی", 950.0, 4200.0),
    ("Video Advertising", "تبلیغات ویدئویی", 1350.0, 5000.0),
]
spend_levels = [500, 1000, 1500, 2500, 3500, 5000, 7000, 9000, 12000, 16000]

rows = []
obs_id = 1
for channel, channel_fa, beta, K in channels:
    sigma = 0.015 * beta
    for level_id, x in enumerate(spend_levels, start=1):
        mu = beta * x / (K + x)
        for replication in (1, 2, 3):
            epsilon = rng.normal(0.0, sigma)
            y = mu + epsilon
            rows.append({
                "Observation_ID": obs_id,
                "Channel_EN": channel,
                "Channel_FA": channel_fa,
                "Spend": x,
                "Spend_Level_ID": level_id,
                "Replication": replication,
                "Set": "Train" if replication in (1, 2) else "Test",
                "True_Mean": mu,
                "Error_Epsilon": epsilon,
                "Sigma_Error": sigma,
                "Response_Y": y,
            })
            obs_id += 1

df = pd.DataFrame(rows)
assert len(df) == 120
assert (df["Response_Y"] > 0).all()

output_path = Path(__file__).resolve().parents[1] / "data" / "full_generation_data.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False, encoding="utf-8-sig")
print(f"Generated dataset saved to: {output_path}")

# برآورد جداگانه پارامترها برای هر کانال با حداقل مربعات غیرخطی
results = []
for channel, channel_fa, beta_true, K_true in channels:
    d = df[(df.Channel_EN == channel) & (df.Set == "Train")]
    x = d["Spend"].to_numpy(dtype=float)
    y = d["Response_Y"].to_numpy(dtype=float)

    def resid(p):
        beta, K = p
        return y - beta*x/(K+x)

    initial = [max(y)*1.10, np.median(spend_levels)]
    fit = least_squares(resid, initial,
                        bounds=([1e-8, 1e-8], [np.inf, np.inf]))
    beta_hat, K_hat = fit.x
    results.append({
        "Channel_EN": channel,
        "Beta_True": beta_true,
        "K_True": K_true,
        "Beta_Estimated": beta_hat,
        "K_Estimated": K_hat,
        "Converged": fit.success,
    })

print(df.head())
print(pd.DataFrame(results))
