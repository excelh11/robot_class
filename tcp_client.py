"""[3편 16교시] TCP 클라이언트 — 로봇 제어기에 명령을 보내고 응답을 받는다"""
import socket

HOST, PORT = "127.0.0.1", 5005
commands = ["PING", "MOVE 15 30 -20", "MOVE 0 175 0", "MOVE a b c", "QUIT"]

with socket.create_connection((HOST, PORT), timeout=2.0) as sock:
    reader = sock.makefile("r", encoding="utf-8")
    for cmd in commands:
        sock.sendall((cmd + "\n").encode("utf-8"))           # 문자열 → bytes 로 바꿔 보냄
        if cmd == "QUIT":
            print("[client] QUIT 보냄")
            break
        print(f"[client] {cmd:15s} → {reader.readline().strip()}")
