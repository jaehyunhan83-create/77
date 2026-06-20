"""
적 캐릭터 클래스
"""

import pygame


class Enemy(pygame.sprite.Sprite):
    """적 캐릭터"""
    
    def __init__(self, x, y, width=40, height=40):
        """
        적 초기화
        
        Args:
            x: 초기 X 좌표
            y: 초기 Y 좌표
            width: 적 너비
            height: 적 높이
        """
        super().__init__()
        
        self.width = width
        self.height = height
        self.image = pygame.Surface((width, height))
        self.image.fill((255, 0, 0))  # 빨간색 사각형
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.speed = 2
        self.vel_x = self.speed
        self.vel_y = 0
    
    def update(self):
        """적 상태 업데이트"""
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
    
    def draw(self, screen):
        """적 그리기
        
        Args:
            screen: pygame 화면 객체
        """
        screen.blit(self.image, self.rect)
