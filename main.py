#!/usr/bin/env python3
"""
Python PC 게임 메인 파일
"""

import sys
from game.game import Game


def main():
    """
    게임 메인 함수
    """
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
