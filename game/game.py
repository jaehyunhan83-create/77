"""
메인 게임 클래스
"""

import pygame
import sys
from game.player import Player


class Game:
    """게임 관리 클래스"""

    def __init__(self, width=800, height=600, title="My Game"):
        """
        게임 초기화
        
        Args:
            width: 화면 너비
            height: 화면 높이
            title: 게임 제목
        """
        pygame.init()
        
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.fps = 60
        
        # 게임 객체 초기화
        self.player = Player(width // 2, height // 2)
        
    def handle_events(self):
        """이벤트 처리"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
    
    def update(self):
        """게임 상태 업데이트"""
        self.player.update()
    
    def draw(self):
        """화면 그리기"""
        self.screen.fill((0, 0, 0))  # 검은 배경
        
        # 게임 객체 그리기
        self.player.draw(self.screen)
        
        pygame.display.flip()
    
    def run(self):
        """게임 메인 루프"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.fps)
        
        pygame.quit()
        sys.exit()
