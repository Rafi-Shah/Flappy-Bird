import pygame as pg
import sys, time
from bird import Bird
from pipe import Pipe

pg.init()

class Game:
    def __init__(self):
        self.width = 600
        self.height = 768
        self.scale_factor = 1.5

        self.win = pg.display.set_mode((self.width, self.height))
        self.clock = pg.time.Clock()

        self.move_speed = 250
        self.bird = Bird(self.scale_factor)

        self.is_enter_pressed = False
        self.pipes = []
        self.pipe_generate_counter = 0

        self.game_active = True
        self.score = 0
        self.font = pg.font.Font("Assets/font.ttf", 24)
        self.button_font = pg.font.Font("Assets/font.ttf", 30)

        # Create restart button
        self.restart_button = pg.Rect(self.width // 2 - 100, 650, 200, 50)

        self.setUpBgAndGround()
        self.gameLoop()

    def gameLoop(self):
        last_time = time.time()

        while True:
            new_time = time.time()
            dt = new_time - last_time
            last_time = new_time

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()

                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_RETURN:
                        self.is_enter_pressed = True
                        self.bird.update_on = True

                    if event.key == pg.K_SPACE and self.is_enter_pressed:
                        self.bird.flap(dt)
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_r and not self.game_active:
                        self.restartGame()
                
                if event.type == pg.MOUSEBUTTONDOWN:
                    if not self.game_active and self.restart_button.collidepoint(event.pos):
                        self.restartGame()
            if self.game_active:
                self.updateEverything(dt)
                self.checkCollisions()

            self.drawEverything()
            pg.display.update()
            self.clock.tick(60)

    def checkCollisions(self):
        # ground collision
        if self.bird.rect.bottom >= 568:
            self.game_active = False
            self.is_enter_pressed = False
            self.bird.update_on = False

        # pipe collision
        for pipe in self.pipes:
            if (self.bird.rect.colliderect(pipe.rect_up) or
                self.bird.rect.colliderect(pipe.rect_down)):
                self.game_active = False
                self.is_enter_pressed = False
                self.bird.update_on = False
    def updateScore(self):
        for pipe in self.pipes:
            if not hasattr(pipe, "passed"):
                pipe.passed = False
        
            # bird pipe cross check
            if pipe.rect_up.right < self.bird.rect.left and not pipe.passed:
                self.score += 1
                pipe.passed = True


    def updateEverything(self, dt):
        if self.is_enter_pressed:
            # ground move
            self.ground1_rect.x -= int(self.move_speed * dt)
            self.ground2_rect.x -= int(self.move_speed * dt)

            if self.ground1_rect.right < 0:
                self.ground1_rect.x = self.ground2_rect.right
            if self.ground2_rect.right < 0:
                self.ground2_rect.x = self.ground1_rect.right

            # pipe generation
            self.pipe_generate_counter += 1
            if self.pipe_generate_counter > 90:
                self.pipes.append(Pipe(self.scale_factor, self.move_speed))
                self.pipe_generate_counter = 0

            # pipe update
            for pipe in self.pipes:
                pipe.update(dt)

            # remove off screen pipes
            if self.pipes and self.pipes[0].rect_up.right < 0:
                self.pipes.pop(0)

            if self.game_active:
               self.checkCollisions()
               self.updateScore()    

        self.bird.update(dt)

    def drawEverything(self):
        self.win.blit(self.bg_img, (0, -300))

        for pipe in self.pipes:
            pipe.drawPipe(self.win)

        self.win.blit(self.ground1_img, self.ground1_rect)
        self.win.blit(self.ground2_img, self.ground2_rect)

        self.win.blit(self.bird.image, self.bird.rect)

        score_text = self.font.render(f"Score: {self.score}", True, (0, 0, 0))
        self.win.blit(score_text, (20, 20))
        
        # Draw restart button if game is over
        if not self.game_active:
            button_text = self.button_font.render("Restart", True, (0, 0, 0))
            text_rect = button_text.get_rect(center=self.restart_button.center)
            self.win.blit(button_text, text_rect)

    def setUpBgAndGround(self):
        self.bg_img = pg.transform.scale_by(
            pg.image.load("assets/bg.png").convert(),
            self.scale_factor
        )

        self.ground1_img = pg.transform.scale_by(
            pg.image.load("assets/ground.png").convert(),
            self.scale_factor
        )

        self.ground2_img = pg.transform.scale_by(
            pg.image.load("assets/ground.png").convert(),
            self.scale_factor
        )

        self.ground1_rect = self.ground1_img.get_rect()
        self.ground2_rect = self.ground2_img.get_rect()

        self.ground1_rect.x = 0
        self.ground2_rect.x = self.ground1_rect.right

        self.ground1_rect.y = 568
        self.ground2_rect.y = 568
    
    def restartGame(self):
        self.score = 0
        self.pipes.clear()

        self.bird.restart()
        self.bird.update_on = False

        self.is_enter_pressed = False
        self.game_active = True

        self.pipe_generate_counter = 0

        self.ground1_rect.x = 0
        self.ground2_rect.x = self.ground1_rect.right


Game()