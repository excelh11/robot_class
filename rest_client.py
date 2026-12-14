"""[3편 16교시] REST API 클라이언트 — requests 로 상태 조회·이동 요청"""
import requests

BASE = "http://127.0.0.1:8000"

r = requests.get(f"{BASE}/status", timeout=2)
print("GET  /status →", r.status_code, r.json())

r = requests.post(f"{BASE}/move", json={"joints_deg": [15, 20, 10, 0, 45, 0]}, timeout=2)
print("POST /move (정상) →", r.status_code, r.json())

r = requests.post(f"{BASE}/move", json={"joints_deg": [0, 175, -160, 0, 0, 0]}, timeout=2)
print("POST /move (한계 초과) →", r.status_code, r.json())

r = requests.post(f"{BASE}/move", json={"angle": 10}, timeout=2)
print("POST /move (형식 오류) →", r.status_code, r.json())

r = requests.get(f"{BASE}/status", timeout=2)
print("GET  /status →", r.status_code, r.json())
