import pygame
import random

pygame.init()

W, H = 600, 500
PLAYER_SPEED = 5

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Sprite Collector")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32)

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface((30, 20))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))

    def update(self, keys):
        dx = (keys[pygame.K_d] - keys[pygame.K_a]) * PLAYER_SPEED
        dy = (keys[pygame.K_s] - keys[pygame.K_w]) * PLAYER_SPEED
        
        self.rect.x = max(0, min(self.rect.x + dx, W - self.rect.width))
        self.rect.y = max(0, min(self.rect.y + dy, H - self.rect.height))

player = GameSprite(pygame.Color('dodgerblue'), W//2, H//2)
all_sprites = pygame.sprite.Group(player)
enemies = pygame.sprite.Group()

for _ in range(7):
    ex = random.randint(0, W - 30)
    ey = random.randint(0, H - 20)
    enemy = GameSprite(pygame.Color('red'), ex, ey)
    enemies.add(enemy)
    all_sprites.add(enemy)

score = 0
running = True

while running:
    screen.fill((30, 30, 30))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    player.update(keys)

    hits = pygame.sprite.spritecollide(player, enemies, True)
    
    for hit in hits:
        score += 1
        print(f"Score: {score}")

    all_sprites.draw(screen)
    
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()