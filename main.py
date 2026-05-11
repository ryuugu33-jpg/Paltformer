import pygame
import json
import sys
from player import Player
from level_config import LEVEL_DATA, SCREEN_WIDTH, SCREEN_HEIGHT, FPS

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Animation Test Platformer")
    clock = pygame.time.Clock()

    # Load animation config
    try:
        with open("animation_config.json", "r") as f:
            anim_configs = json.load(f)
    except FileNotFoundError:
        print("Error: animation_config.json not found.")
        return

    # Prepare level platforms
    platforms = [pygame.Rect(*data) for data in LEVEL_DATA]

    # Create player
    player = Player(100, 300, anim_configs, anim_configs["global_hitbox"])

    running = True
    while running:
        # 1. Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # 2. Update
        player.update(platforms)

        # 3. Draw
        screen.fill((50, 50, 50))  # Dark grey background

        # Draw platforms
        for platform in platforms:
            pygame.draw.rect(screen, (100, 100, 100), platform)
            pygame.draw.rect(screen, (200, 200, 200), platform, 2) # Outline

        # Draw player
        player.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
