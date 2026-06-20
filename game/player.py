"""
플레이어 캐릭터 클래스
"""

import pygame


class Player(pygame.sprite.Sprite):
    """플레이어 캐릭터"""
    
    def __init__(self, x, y, width=50, height=50):
        """
        플레이어 초기화
        
        Args:
            x: 초기 X 좌표
            y: 초기 Y 좌표
            width: 플레이어 너비
            height: 플레이어 높이
        """
        super().__init__()
        
        self.width = width
        self.height = height
        self.image = pygame.Surface((width, height))
        self.image.fill((0, 255, 0))  # 초록색 사각형
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.speed = 5
        self.vel_x = 0
        self.vel_y = 0
    
    def handle_input(self):
        """키보드 입력 처리"""
        keys = pygame.key.get_pressed()
        
        # 수평 이동
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -self.speed
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = self.speed
        else:
            self.vel_x = 0
        
        # 수직 이동
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vel_y = -self.speed
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vel_y = self.speed
        else:
            self.vel_y = 0
    
    def update(self):
        """플레이어 상태 업데이트"""
        self.handle_input()
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
    
    def draw(self, screen):
        """플레이어 그리기
        
        Args:
            screen: pygame 화면 객체
        """
        screen.blit(self.image, self.rect)
