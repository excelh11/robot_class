"""[3편 15교시] 실시간 제어 루프 — 센서는 0.1초마다 값을 넣고, 제어기는 0.3초 안에 값이 안 오면 멈춘다"""
import asyncio
import time

PERIOD = 0.1        # 10 Hz
TIMEOUT = 0.3       # 이 시간 동안 센서 값이 없으면 안전 정지


async def imu_sensor(queue, n_samples):
    """IMU 가 0.1초마다 각속도를 보낸다. n_samples 개를 보낸 뒤 케이블이 빠진 것처럼 멈춘다"""
    next_t = time.perf_counter()
    for i in range(n_samples):
        await queue.put({"seq": i, "gyro_z": round(0.05 * i, 2), "t": time.perf_counter()})
        next_t += PERIOD                                     # 시작 시각 기준으로 다음 시각을 정함
        await asyncio.sleep(max(0.0, next_t - time.perf_counter()))
    print("[imu] 신호 끊김 (케이블 빠짐 가정)")


async def controller(queue):
    """센서 값을 받아 제어 명령을 낸다. TIMEOUT 안에 값이 없으면 정지 명령을 내고 끝낸다"""
    last = None
    while True:
        try:
            msg = await asyncio.wait_for(queue.get(), timeout=TIMEOUT)
        except asyncio.TimeoutError:
            print(f"[ctrl] {TIMEOUT}초 동안 센서 없음 → 속도 0 명령, 안전 정지")
            return
        gap = "" if last is None else f"  간격 {(msg['t'] - last) * 1000:5.1f} ms"
        last = msg["t"]
        print(f"[ctrl] seq={msg['seq']}  gyro_z={msg['gyro_z']:.2f} rad/s → 보정 명령{gap}")


async def main():
    queue = asyncio.Queue()
    await asyncio.gather(imu_sensor(queue, n_samples=6), controller(queue))

asyncio.run(main())
