import pygame as pg

class Bird(pg.sprite.Sprite):
    def __init__(self, scale_factor):
        super().__init__()

        self.img_list = [
            pg.transform.scale_by(pg.image.load("assets/birdup.png").convert_alpha(), scale_factor),
            pg.transform.scale_by(pg.image.load("assets/birddown.png").convert_alpha(), scale_factor)
        ]

        self.image_index = 0
        self.image = self.img_list[self.image_index]

        self.rect = self.image.get_rect(center=(100, 100))

        self.y_velocity = 0
        self.gravity = 800   # FIXED (better physics)
        self.flap_power = -250

        self.anim_counter = 0
        self.update_on = False

    def update(self, dt):
        if self.update_on:
            self.playAnimation()
            self.applyGravity(dt)

    def applyGravity(self, dt):
        self.y_velocity += self.gravity * dt
        self.rect.y += self.y_velocity * dt

    def flap(self, dt):
        self.y_velocity = self.flap_power

    def playAnimation(self):
        self.anim_counter += 1

        if self.anim_counter >= 5:
            self.image_index = 1 - self.image_index
            self.image = self.img_list[self.image_index]
            self.anim_counter = 0

    def restart(self):
        self.rect.center = (100, 100)
        self.y_velocity = 0
        self.image_index = 0
        self.image = self.img_list[self.image_index]