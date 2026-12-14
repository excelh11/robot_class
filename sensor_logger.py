"""[3편 13교시] 관절 센서 로거 — 끄기 전까지 1초마다 관절 각도를 기록한다"""
import math
import os
import signal
import sys
import time

running = True


def stop(signum, frame):
    """kill 이나 Ctrl+C 가 오면 반복을 멈추라고 표시만 한다"""
    global running
    print(f"[logger] 신호 {signal.Signals(signum).name} 받음 → 정리 후 종료", flush=True)
    running = False


signal.signal(signal.SIGTERM, stop)   # kill PID
signal.signal(signal.SIGINT, stop)    # Ctrl+C

print(f"[logger] 시작 PID={os.getpid()}", flush=True)
t = 0
while running:
    j1 = round(30 * math.sin(t / 5), 1)
    print(f"[logger] t={t:3d}s joint_1={j1:6.1f} deg", flush=True)
    t += 1
    time.sleep(1)
print("[logger] 로그 파일 닫음, 종료 코드 0", flush=True)
sys.exit(0)
