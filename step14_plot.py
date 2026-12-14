"""[3편 14교시] matplotlib — 관절 각도와 모터 전류를 시간 그래프로 그려 이상값을 눈으로 찾는다"""
import matplotlib
matplotlib.use("Agg")                     # 화면 창 대신 파일로 저장 (SSH·WSL 에서도 동작)
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("logs/joint_log_clean.csv")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
for j in ["joint_1", "joint_2", "joint_3"]:
    ax1.plot(df["time_s"], df[j], label=j)
ax1.set_ylabel("angle (deg)")
ax1.legend(loc="upper left")
ax1.grid(alpha=0.3)

ax2.plot(df["time_s"], df["current_a"], color="gray", label="raw current")
ax2.plot(df["time_s"], df["current_smooth"], color="tab:blue", label="moving median (5)")
ax2.axhline(2.0, color="red", linestyle="--", label="limit 2.0 A")
spike = df[df["current_a"] > 2.0]
ax2.scatter(spike["time_s"], spike["current_a"], color="red", zorder=3, label="over limit")
ax2.set_xlabel("time (s)")
ax2.set_ylabel("current (A)")
ax2.legend(loc="upper right")
ax2.grid(alpha=0.3)

fig.suptitle("joint_2 motor log: home -> pick")
fig.tight_layout()
fig.savefig("logs/joint_plot.png", dpi=120)
print("저장: logs/joint_plot.png")
