"""[3편 14교시] pandas — 관절 센서 CSV 를 읽고, 빈 값·이상값을 찾고, 손끝 좌표를 붙여 저장한다"""
import pandas as pd

from mylib import kinematics

df = pd.read_csv("logs/joint_log.csv")
print("① 모양(행, 열):", df.shape)
print(df.head(3))

print("\n② 빈 값 개수:")
print(df.isna().sum()[lambda s: s > 0])

df["temp_c"] = df["temp_c"].interpolate()                       # 앞뒤 값의 중간으로 채움
print("   채운 뒤 t=4.5 온도:", df.loc[df["time_s"] == 4.5, "temp_c"].item())

print("\n③ 전류·온도 요약:")
print(df[["current_a", "temp_c"]].describe().loc[["mean", "max"]].round(2))

LIMIT_A = 2.0
over = df[df["current_a"] > LIMIT_A]
print(f"\n④ 전류 {LIMIT_A} A 초과:")
print(over[["time_s", "joint_2", "current_a"]].to_string(index=False))

df["current_smooth"] = df["current_a"].rolling(window=5, center=True, min_periods=1).median().round(2)
print("   t=3.0 원래 값 → 이동 중앙값:", df.loc[30, "current_a"], "→", df.loc[30, "current_smooth"])

xyz = df.apply(lambda r: kinematics.fk(r["joint_1"], r["joint_2"], r["joint_3"]), axis=1)
df[["x", "y", "z"]] = pd.DataFrame(xyz.tolist(), index=df.index)
print("\n⑤ 처음과 마지막 손끝 좌표 (m):")
print(df.iloc[[0, -1]][["time_s", "x", "y", "z"]].to_string(index=False))

df.to_csv("logs/joint_log_clean.csv", index=False)
print("\n저장: logs/joint_log_clean.csv", df.shape)
