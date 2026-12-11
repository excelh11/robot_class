"""[8교시] mylib — JSON 설정 파일 읽기·쓰기"""
import json


def load(path="robot_params.json"):
    """JSON 파일을 읽어 딕셔너리로 돌려준다"""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(data, path):
    """딕셔너리를 JSON 파일로 저장한다"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path
