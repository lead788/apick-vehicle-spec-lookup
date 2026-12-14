#!/usr/bin/env python3
"""차량 제원 조회표 — 차명으로 제조사·연식·등급별 배기량·연비·타이어·크기 등 제원을 조회해 비교표를 만듭니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
