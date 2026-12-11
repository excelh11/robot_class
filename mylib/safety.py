"""[8교시] mylib — 관절·목표 지점 안전 검사"""
import math
from mylib import links
from mylib.kinematics import distance


def clamp(value, lo, hi):
    """범위를 벗어난 값을 경계값으로 붙여 준다"""
    return max(lo, min(hi, value))


def check_joint(name, deg):
    """관절 하나를 검사해 (통과 여부, 설명) 을 돌려준다"""
    lo, hi = links.LIMITS[name]
    if not math.isfinite(deg):
        return False, f"{name}: 유한한 각도가 필요합니다"
    if deg < lo or deg > hi:
        return False, f"{name} {deg:.1f} deg 는 한계 {lo}~{hi} 밖"
    if abs(deg) > max(abs(lo), abs(hi)) * 0.8:
        return True, f"{name} {deg:.1f} deg 는 한계의 80% 초과 — 천천히 이동"
    return True, f"{name} {deg:.1f} deg OK"


def check_target(x, y, z):
    """목표 좌표가 작업 반경 안인지 검사한다"""
    d = distance(x, y, z)
    if d > links.reach_max():
        return False, f"도달 불가 {d:.3f} m > 최대 {links.reach_max():.2f} m"
    if d < links.reach_min():
        return False, f"너무 가까움 {d:.3f} m < 최소 {links.reach_min():.2f} m"
    return True, f"도달 가능 {d:.3f} m (여유 {links.reach_max() - d:.3f} m)"


def safe_angles(angles):
    """6축 각도를 한계 안으로 클램핑하고 수정된 관절 번호를 함께 돌려준다"""
    if len(angles) != 6 or any(not math.isfinite(a) for a in angles):
        raise ValueError("유한한 각도 6개가 필요합니다")
    clipped = [clamp(a, *links.LIMITS[n]) for a, n in zip(angles, links.JOINT_NAMES)]
    changed = [i + 1 for i, (a, c) in enumerate(zip(angles, clipped)) if a != c]
    return clipped, changed
