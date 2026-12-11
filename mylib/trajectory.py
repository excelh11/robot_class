"""[8교시] mylib — 웨이포인트 보간과 JointTrajectory 메시지 모양 만들기"""
import math

from mylib.links import JOINT_NAMES


def interpolate(start, goal, steps=4):
    """시작 자세 → 목표 자세를 steps 등분한 관절 각도 목록 (마지막은 goal)"""
    poses = []
    for s in range(1, steps + 1):
        t = s / steps
        poses.append([round(a + (b - a) * t, 1) for a, b in zip(start, goal)])
    return poses


def to_radians(pose):
    """도 단위 자세 → 라디안 목록"""
    return [round(math.radians(v), 4) for v in pose]


def joint_trajectory(start, goal, seconds=2.0, steps=4):
    """trajectory_msgs/msg/JointTrajectory 와 같은 모양의 딕셔너리"""
    points = []
    for i, pose in enumerate(interpolate(start, goal, steps), start=1):
        points.append({
            "positions": to_radians(pose),
            "time_from_start": round(seconds * i / steps, 1),
        })
    return {"joint_names": list(JOINT_NAMES), "points": points}


def summary(traj):
    """궤적을 한 줄로 요약"""
    first = traj["points"][0]
    last = traj["points"][-1]
    return (f"{len(traj['joint_names'])}축, {len(traj['points'])}점, "
            f"{last['time_from_start']} s | 시작 {first['positions'][:3]} → 끝 {last['positions'][:3]} (rad)")
