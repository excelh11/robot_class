"""[3편 15교시] 순서대로 읽기 vs asyncio 로 동시에 읽기 — 센서 3개 (카메라 0.3초, 라이다 0.2초, IMU 0.1초)"""
import asyncio
import time

DELAY = {"camera": 0.3, "lidar": 0.2, "imu": 0.1}     # 센서마다 응답이 오기까지 걸리는 시간 (초)


def read_sync(name):
    time.sleep(DELAY[name])                        # 기다리는 동안 다른 일을 못 함
    return f"{name} OK"


async def read_async(name):
    await asyncio.sleep(DELAY[name])               # 기다리는 동안 다른 센서 일을 하러 감
    return f"{name} OK"


t0 = time.perf_counter()
results = [read_sync(n) for n in DELAY]
print(f"순서대로: {results}  {time.perf_counter() - t0:.2f} 초")


async def main():
    t0 = time.perf_counter()
    results = await asyncio.gather(*(read_async(n) for n in DELAY))
    print(f"동시에  : {results}  {time.perf_counter() - t0:.2f} 초")

asyncio.run(main())
