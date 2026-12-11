"""[8교시] mylib — 각도 변환과 정기구학(FK)"""
import math

from mylib.links import BASE_Z, L1, L2


def deg2rad(deg):
    """도 → 라디안 (ROS 2 메시지는 라디안을 씁니다)"""
    return deg * math.pi / 180.0


def rad2deg(rad):
    """라디안 → 도"""
    return rad * 180.0 / math.pi


def fk_planar(th2, th3, l1=L1, l2=L2):
    """어깨·팔꿈치 각도(deg) → (수평거리 r, 어깨 기준 높이 h)"""
    t2 = math.radians(th2)
    t23 = math.radians(th2 + th3)
    return l1 * math.cos(t2) + l2 * math.cos(t23), l1 * math.sin(t2) + l2 * math.sin(t23)


def fk(th1, th2, th3):
    """관절 3개(deg) → 끝단 좌표 (x, y, z) m"""
    r, h = fk_planar(th2, th3)
    return (round(r * math.cos(math.radians(th1)), 3),
            round(r * math.sin(math.radians(th1)), 3),
            round(BASE_Z + h, 3))


def distance(x, y, z):
    """어깨 축에서 목표 지점까지의 3차원 거리"""
    return math.hypot(math.hypot(x, y), z - BASE_Z)
