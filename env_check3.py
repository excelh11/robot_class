"""[3편 12-0] 3편 준비 점검 — Ubuntu · 가상환경 · 3편 패키지 · 1편 mylib"""
import importlib.util
import platform
import shutil
import sys
from importlib.metadata import version

print(f"Python {sys.version.split()[0]}  (Ubuntu 24.04 기본 3.12)")
print("운영체제:", platform.freedesktop_os_release().get("PRETTY_NAME", platform.system()))
print("실행 중인 python:", sys.executable)
print("가상환경(.venv) 안:", "OK" if sys.prefix != sys.base_prefix else "아님 → source .venv/bin/activate")
print("git 명령:", "OK" if shutil.which("git") else "없음 → sudo apt install -y git")

for name, pip_name in [("pandas", "pandas"), ("matplotlib", "matplotlib"),
                       ("serial", "pyserial"), ("requests", "requests"), ("flask", "flask"),
                       ("yaml", "pyyaml"), ("setuptools", "setuptools"), ("typeguard", "typeguard")]:
    if importlib.util.find_spec(name):
        print(f"{pip_name} {version(pip_name)}: OK")
    else:
        print(f"{pip_name}: 없음 → python -m pip install {pip_name}")

try:
    from mylib import kinematics, links
    print(f"mylib: OK (최대 도달 {links.reach_max():.2f} m, fk(15, 30, -20) = {kinematics.fk(15.0, 30.0, -20.0)})")
except ImportError as e:
    print(f"mylib: 없음 ({e}) → 1편에서 만든 mylib 폴더를 이 폴더에 두세요")
