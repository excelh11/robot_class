"""[3편 16교시] REST API 서버 — 웹 주소로 로봇 상태를 묻고(GET), 이동을 요청한다(POST)"""
import math
from flask import Flask, jsonify, request

from mylib import kinematics, links, safety

app = Flask(__name__)
state = {"joints_deg": list(links.HOME), "moving": False}


@app.get("/status")
def status():
    j = state["joints_deg"]
    return jsonify(joints_deg=j, tip_xyz=kinematics.fk(j[0], j[1], j[2]), moving=state["moving"])


@app.post("/move")
def move():
    body = request.get_json(silent=True)
    angles = body.get("joints_deg") if isinstance(body, dict) else None
    if not isinstance(angles, list) or len(angles) != 6:
        return jsonify(ok=False, error="joints_deg 에 각도 6개가 필요합니다"), 400
    if any(type(a) not in (int, float) or not math.isfinite(a) for a in angles):
        return jsonify(ok=False, error="유한한 숫자 각도가 필요합니다"), 400
    clipped, changed = safety.safe_angles(angles)
    if changed:
        return jsonify(ok=False, error=f"한계를 넘은 관절 {changed}", suggestion=clipped), 422
    state["joints_deg"] = clipped
    return jsonify(ok=True, joints_deg=clipped)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
