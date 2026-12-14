"""[3편 14교시] 관절 센서 로그를 CSV 파일로 저장한다 (로봇이 6초 동안 홈 → 픽 자세로 움직인 기록)"""
import csv
import os
import random

from mylib import links, trajectory

random.seed(0)
os.makedirs("logs", exist_ok=True)

goal = [15.0, 20.0, 10.0, 0.0, 45.0, 0.0]                 # 픽 자세 (deg)
poses = [links.HOME] + trajectory.interpolate(links.HOME, goal, steps=60)   # 0.1초 간격 61개

with open("logs/joint_log.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["time_s", "joint_1", "joint_2", "joint_3", "current_a", "temp_c"])
    w.writeheader()
    for i, pose in enumerate(poses):
        t = round(i * 0.1, 1)
        current = round(1.2 + 0.3 * abs(pose[1] - 30) / 10 + random.uniform(-0.05, 0.05), 2)
        if t == 3.0:
            current = 3.4                                    # 순간적으로 튄 전류 (이상값)
        temp = "" if t == 4.5 else round(35 + t * 0.5 + random.uniform(-0.2, 0.2), 1)   # 한 번 빠진 온도 값
        w.writerow({"time_s": t, "joint_1": pose[0], "joint_2": pose[1], "joint_3": pose[2],
                    "current_a": current, "temp_c": temp})

print("저장: logs/joint_log.csv", f"({len(poses)}줄 + 제목 1줄)")
