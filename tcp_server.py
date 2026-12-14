"""[3편 16교시] TCP 서버 — 로봇 제어기 흉내. 'MOVE j1 j2 j3' 한 줄을 받으면 검사 후 손끝 좌표를 돌려준다"""
import socket

from mylib import kinematics, safety

HOST, PORT = "127.0.0.1", 5005       # 127.0.0.1 = 내 컴퓨터 자신. 실제 로봇이면 로봇 제어기 IP


def handle(line):
    """명령 한 줄 → 응답 한 줄"""
    parts = line.split()
    if not parts:
        return "ERROR 빈 명령"
    if parts[0] == "PING":
        return "PONG"
    if parts[0] == "MOVE" and len(parts) == 4:
        try:
            j1, j2, j3 = map(float, parts[1:])
        except ValueError:
            return "ERROR 숫자가 아닌 각도"
        for name, deg in zip(["joint_1", "joint_2", "joint_3"], [j1, j2, j3]):
            ok, why = safety.check_joint(name, deg)
            if not ok:
                return f"ERROR {why}"
        x, y, z = kinematics.fk(j1, j2, j3)
        return f"OK x={x} y={y} z={z}"
    return f"ERROR 모르는 명령: {line}"


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # 껐다 바로 켜도 포트를 다시 쓰게
    srv.bind((HOST, PORT))
    srv.listen()
    print(f"[server] {HOST}:{PORT} 에서 기다리는 중", flush=True)
    conn, addr = srv.accept()
    with conn, conn.makefile("r", encoding="utf-8") as reader:
        print(f"[server] 연결됨 {addr[0]}", flush=True)
        for line in reader:                                  # 줄바꿈(\n) 하나가 명령 하나
            line = line.strip()
            if line == "QUIT":
                break
            reply = handle(line)
            print(f"[server] 받음 '{line}' → '{reply}'", flush=True)
            conn.sendall((reply + "\n").encode("utf-8"))
    print("[server] 연결 종료", flush=True)
