import pygame
from animation import Animation

class Player:
    def __init__(self, x, y, anim_configs, global_hitbox_config):
        self.animations = {
            "idle": Animation(anim_configs["idle"]),
            "walk": Animation(anim_configs["walk"]),
            "jump": Animation(anim_configs["jump"])
        }
        self.current_state = "idle"
        self.facing_left = True  # Sprites are facing left by default

        # Position and velocity
        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(0, 0)

        # Constants
        self.SPEED = 5
        self.JUMP_FORCE = -15
        self.GRAVITY = 0.8

        # Hitbox
        self.hitbox_size = (global_hitbox_config["width"], global_hitbox_config["height"])
        self.rect = pygame.Rect(x, y, *self.hitbox_size)

        self.on_ground = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.vel.x = 0

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.vel.x = -self.SPEED
            self.facing_left = True
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.vel.x = self.SPEED
            self.facing_left = False

        if (keys[pygame.K_w] or keys[pygame.K_UP] or keys[pygame.K_SPACE]) and self.on_ground:
            self.vel.y = self.JUMP_FORCE
            self.on_ground = False

    def apply_physics(self, platforms):
        # Apply gravity
        self.vel.y += self.GRAVITY

        # Horizontal movement
        self.pos.x += self.vel.x
        self.rect.x = int(self.pos.x)
        self.collide_with_platforms(platforms, 'horizontal')

        # Vertical movement
        self.pos.y += self.vel.y
        self.rect.y = int(self.pos.y)
        self.on_ground = False # Reset before collision check
        self.collide_with_platforms(platforms, 'vertical')

    def collide_with_platforms(self, platforms, direction):
        for platform_rect in platforms:
            if self.rect.colliderect(platform_rect):
                if direction == 'horizontal':
                    if self.vel.x > 0:
                        self.rect.right = platform_rect.left
                    elif self.vel.x < 0:
                        self.rect.left = platform_rect.right
                    self.pos.x = self.rect.x
                elif direction == 'vertical':
                    if self.vel.y > 0:
                        self.rect.bottom = platform_rect.top
                        self.on_ground = True
                        self.vel.y = 0
                    elif self.vel.y < 0:
                        self.rect.top = platform_rect.bottom
                        self.vel.y = 0
                    self.pos.y = self.rect.y

    def update_state(self):
        previous_state = self.current_state

        if not self.on_ground:
            self.current_state = "jump"
        elif abs(self.vel.x) > 0:
            self.current_state = "walk"
        else:
            self.current_state = "idle"

        if previous_state != self.current_state:
            self.animations[self.current_state].reset()

        self.animations[self.current_state].update()

    def draw(self, surface):
        # Get current frame from the active animation
        # Flip is False if facing_left (since default is left)
        # Flip is True if facing_right (facing_left is False)
        flip = not self.facing_left
        frame = self.animations[self.current_state].get_current_frame(flip=flip)

        # Center the sprite on the hitbox
        frame_rect = frame.get_rect()
        frame_rect.centerx = self.rect.centerx
        frame_rect.bottom = self.rect.bottom

        surface.blit(frame, frame_rect)

        # Uncomment to debug hitbox
        # pygame.draw.rect(surface, (255, 0, 0), self.rect, 2)

    def update(self, platforms):
        self.handle_input()
        self.apply_physics(platforms)
        self.update_state()
