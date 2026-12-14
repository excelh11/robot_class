"""[3편 16교시] Serial 통신 — 장치 없이 'loop://'(보낸 것이 그대로 돌아오는 가상 포트)로 연습한다"""
import serial

PORT = "loop://"            # 실제 장치면 "/dev/ttyUSB0" 또는 "/dev/ttyACM0"
BAUD = 115200               # 보내는 쪽과 받는 쪽이 같은 속도여야 글자가 깨지지 않음

with serial.serial_for_url(PORT, baudrate=BAUD, timeout=1.0) as ser:
    print("포트:", ser.name, "| 속도:", ser.baudrate, "bps")

    cmd = "GRIP 0.045\n"                                   # 그리퍼를 45 mm 로 닫으라는 명령 한 줄
    n = ser.write(cmd.encode("ascii"))                     # 문자열 → bytes
    print(f"보냄 {n} bytes:", cmd.encode("ascii"))

    raw = ser.readline()                                   # \n 이 올 때까지 읽음 (최대 timeout 초)
    print("받음 bytes:", raw)
    print("받음 글자:", raw.decode("ascii").strip())

    width = float(raw.decode("ascii").split()[1])
    print(f"해석: 명령 {raw.split()[0].decode()}, 폭 {width * 1000:.0f} mm")

    print("아무것도 안 보낸 뒤 readline():", ser.readline(), "(timeout 1초 뒤 빈 bytes)")
