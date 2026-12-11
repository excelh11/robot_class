"""[8교시] mylib — 로봇 상수(링크 길이·관절 한계)와 조회 함수"""

L1 = 0.40
L2 = 0.30
BASE_Z = 0.20

JOINT_NAMES = [f"joint_{i}" for i in range(1, 7)]

HOME = [0.0, 30.0, -20.0, 0.0, 0.0, 0.0]      # 홈 자세 (deg)

LIMITS = {
    "joint_1": (-170.0, 170.0),
    "joint_2": (-110.0, 110.0),
    "joint_3": (-150.0, 150.0),
    "joint_4": (-180.0, 180.0),
    "joint_5": (-120.0, 120.0),
    "joint_6": (-360.0, 360.0),
}


def reach_max():
    """팔을 완전히 폈을 때의 최대 도달 거리 (m)"""
    return L1 + L2


def reach_min():
    """접었을 때의 최소 반경 (m)"""
    return abs(L1 - L2)
