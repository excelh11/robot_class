# 🤖 로봇 Python 기초 실습 — robot_class

> 6축 매니퓰레이터(로봇 팔)를 예제로 Python 프로그래밍의 기초부터 모듈화, 데이터 분석, 비동기 처리, 장치 통신까지 단계적으로 학습하는 교육용 프로젝트입니다.

## 1. 프로젝트 소개

이 저장소는 로봇 Python 기초 강의안 1~3편의 실습 결과물을 관리하기 위한 공간입니다. Python으로 로봇의 관절 각도와 손끝 좌표를 계산하고, 센서 데이터를 기록·분석하며, 다른 프로그램과 명령 및 상태 정보를 주고받는 방법을 학습합니다.

**실제 로봇 없이도 실습할 수 있습니다.** 센서 데이터와 로봇 제어기는 프로그램으로 모의하며, 실제 모터 구동이나 산업용 안전 제어를 수행하지 않습니다.

## 2. 학습 내용

| 과정 | 주요 학습 내용 | 로봇 분야 활용 |
|---|---|---|
| 1편 | Python 문법, 함수, 클래스, 예외 처리, 모듈, 순기구학(FK) | 관절 각도 검사, 손끝 좌표 계산, 코드 모듈화 |
| 2편 | 가상환경, YAML, SciPy, 회전 및 쿼터니언, pytest | 설정 파일 관리, 자세 표현, 자동 테스트 |
| 3편 12교시 | Git · GitHub | 코드 변경 기록, 복구 및 공유 |
| 3편 13교시 | Process · Signal · 로그 | 센서 프로그램 실행·검색·종료 |
| 3편 14교시 | CSV · pandas · matplotlib | 가상 관절 데이터 분석 및 시각화 |
| 3편 15교시 | asyncio · Queue · Timeout | 비동기 센서 처리와 데이터 끊김 감지 |
| 3편 16교시 | TCP · Serial · REST API | 명령과 상태 정보 송수신, 입력값 검사 |

## 3. 개발 환경

| 항목 | 환경 |
|---|---|
| 운영체제 | 1~2편: Windows / 3편: Ubuntu 24.04 LTS (WSL 또는 직접 설치) |
| 언어 | Python 3.12 |
| 편집기 | Visual Studio Code |
| 가상환경 | `venv` (`.venv` 폴더) |
| 버전 관리 | Git · GitHub |
| 3편 주요 패키지 | pandas, matplotlib, pyserial, requests, flask |

## 4. 프로젝트 구조

12교시에서 최초로 GitHub에 올릴 때는 `mylib`, `robot_params.json`, `env_check3.py`, `.gitignore`, `README.md` 등이 포함됩니다. 아래는 **3편 실습을 모두 마친 뒤의 목표 구조**입니다. 실습 진행 상황에 따라 아직 없는 파일이 있을 수 있습니다.

```text
robot_class/
├── README.md
├── .gitignore
├── .venv/                      # 로컬 가상환경 (Git 제외)
├── robot_params.json           # 로봇 설정 데이터
├── mylib/                      # 1편에서 만든 공통 모듈
│   ├── __init__.py
│   ├── links.py                # 링크 길이, 관절 한계 등
│   ├── params.py               # 설정 파일 처리
│   ├── kinematics.py           # 순기구학 계산
│   ├── trajectory.py           # 관절 자세 보간
│   └── safety.py               # 관절 각도 제한 검사
├── env_check3.py               # 실습 환경 점검
├── sensor_logger.py            # 프로세스 및 가상 센서 기록
├── step14_make_csv.py           # 가상 관절 로그 생성
├── step14_pandas.py             # 데이터 분석 및 정리
├── step14_plot.py               # 그래프 생성
├── step15_async_sensors.py      # 동기·비동기 실행 비교
├── step15_realtime_loop.py      # 큐, 10 Hz 모의 루프, 시간 초과
├── tcp_server.py               # TCP 서버
├── tcp_client.py               # TCP 클라이언트
├── step16_serial.py             # 가상 시리얼 송수신
├── rest_server.py              # REST API 서버
├── rest_client.py              # REST API 클라이언트
└── logs/                       # 실행 결과 저장 (Git 제외)
```

## 5. Ubuntu 실습 환경 준비

저장소를 처음 내려받는 경우 자신의 GitHub 저장소 주소를 사용합니다. 이미 `~/robot_class`에서 실습 중이라면 복제하지 않고 해당 폴더로 이동합니다.

```bash
git clone https://github.com/<GitHub아이디>/robot_class.git
cd robot_class
```

Ubuntu 터미널에서 가상환경을 만들고 활성화합니다.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib pyserial requests flask
python env_check3.py
```

`python3 -m venv` 실행에 필요한 패키지가 없다면 `sudo apt install python3-venv`로 설치합니다. `env_check3.py`에서 Python, 가상환경, Git, 패키지 및 `mylib`를 확인합니다.

## 6. 실습 실행 방법

아래 명령은 해당 실습 파일을 작성한 후, 가상환경이 활성화된 `robot_class` 폴더에서 실행합니다.

### 13교시 — 센서 로그와 프로세스 관리

```bash
python sensor_logger.py
```

가상 관절 각도가 약 1초마다 출력됩니다. `Ctrl+C`로 종료합니다.

### 14교시 — 데이터 분석 및 시각화

```bash
python step14_make_csv.py
python step14_pandas.py
python step14_plot.py
```

실행 순서를 지켜야 합니다. `logs/joint_log.csv` → `logs/joint_log_clean.csv` → `logs/joint_plot.png`가 생성됩니다. 의도적으로 만든 전류 이상값과 온도 누락값을 분석합니다.

### 15교시 — 비동기 센서 처리

```bash
python step15_async_sensors.py
python step15_realtime_loop.py
```

동기 방식(약 0.6초)과 비동기 방식(약 0.3초)을 비교합니다. 두 번째 실습에서는 약 0.1초 간격으로 가상 IMU 데이터 6개를 전달하고, 다음 데이터를 기다리는 시간 제한(0.3초)에 도달하면 정지 모의 메시지를 출력합니다. 실제 센서 측정이나 모터 정지는 수행하지 않습니다.

### 16교시 — TCP · Serial · REST API

**TCP:** 터미널 A에서 `python tcp_server.py`를 실행하고, 같은 가상환경을 활성화한 터미널 B에서 `python tcp_client.py`를 실행합니다. 주소는 `127.0.0.1:5005`입니다. 연결 확인, 관절 각도 검사, FK 결과 응답을 연습합니다. 클라이언트의 `QUIT` 요청으로 서버가 종료됩니다.

**Serial:** `python step16_serial.py`를 실행합니다. `loop://` 가상 포트에서 보낸 데이터를 그대로 받는 송수신 실습입니다.

**REST API:** 터미널 A에서 `python rest_server.py`를 실행하고, 터미널 B에서 `python rest_client.py`를 실행합니다. 주소는 `http://127.0.0.1:8000`입니다. `/status` 상태 조회와 `/move` 관절 상태 변경 요청을 연습합니다. 실습 후 터미널 A에서 `Ctrl+C`로 서버를 종료합니다.

TCP와 REST는 각각 `safety.check_joint()`와 `safety.safe_angles()`를 재사용하여 관절 각도 제한을 검사합니다. Serial 실습은 루프백 송수신만 확인합니다.

## 7. GitHub 변경 내용 올리기

실습 파일을 추가하거나 수정한 뒤 아래 명령으로 변경 사항을 기록합니다.

```bash
git status
git add .
git diff --cached
git commit -m "로봇 Python 실습 내용 업데이트"
git push
```

가상환경, 실행 로그, 생성된 PNG 등은 교안의 `.gitignore` 설정에 따라 Git 기록에서 제외합니다. 비밀번호, 개인 액세스 토큰 등 인증 정보도 저장소에 올리지 않습니다.

## 8. 실습 시 주의사항

- 이 프로젝트는 교육용 모의 실습입니다. 실제 로봇 제어기에 연결하기 위한 완성된 제어 시스템이 아닙니다.
- `safety.py`의 관절 각도 검사는 충돌 방지나 전체 로봇 안전을 보장하지 않습니다.
- asyncio의 시간 제한은 하드 실시간 동작이나 실제 안전 정지를 보장하지 않습니다.
- TCP 및 REST 실습은 내 컴퓨터의 로컬 주소를 사용하며 외부 네트워크에 공개하는 실습이 아닙니다.
- ROS 2는 후속 과정에서 다루며, 3편 기본 실습 실행에 ROS 2 설치가 필수는 아닙니다.

## 9. 참고 자료

- [Python 공식 문서](https://docs.python.org/3.12/)
- [Git 공식 문서](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com/)
- [pandas 공식 문서](https://pandas.pydata.org/docs/)
- [Matplotlib 공식 문서](https://matplotlib.org/stable/)
- [ROS 2 공식 문서](https://docs.ros.org/)

---

**학습 목표:** 로봇 프로그램을 작성하는 것에서 나아가, 코드의 변경을 관리하고 센서 데이터를 처리하며 다른 장치와 통신하는 기본 능력을 기릅니다.
