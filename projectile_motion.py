import pygame
import math

g = 9.81
WIDTH = 900
HEIGHT = 900
FPS = 60
win = pygame.display.set_mode((WIDTH, HEIGHT))
m = 0.62
k = 0.002
r = 12
mu = 0.06

class projectile:
    def __init__(self,x ,y , angle, vel, r):
        self.x = x
        self.y = y
        self.angle = angle
        self.vel = vel
        self.velx = self.vel * math.cos(math.radians(self.angle))
        self.vely = -(self.vel * math.sin(math.radians(self.angle)))
        self.r = r
    def launch(self,dt):
        if self.y == 570:
             ax = -mu * g
             self.velx += ax * dt
             self.x += self.velx * dt
        dragy = (k / m) * self.vely * abs(self.vely)
        ay = g - dragy
        self.vely += dt * ay
        drag_x = (-k/m) * self.velx * abs(self.velx)
        self.velx += drag_x * dt
        self.x += dt * self.velx
        self.y += dt * self.vely

        

    def draw(self):
        pygame.draw.circle(win, 'Red', (self.x, self.y), self.r)


def main(xx, yy, ang, vv, r):
    running = True
    clock = pygame.time.Clock()
    ball = projectile(xx, yy, ang, vv, r)
    while running == True:
        dt = clock.tick(FPS) / 1000
        win.fill((0,0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        
        
        ball.draw()
        ball.launch(dt)
        if ball.y > HEIGHT - r:
             ball.y = HEIGHT - r
             ball.vely *= -0.8
             ball.velx *= 0.8
        if ball.x > WIDTH - r:
             ball.x = WIDTH - r
             ball.velx *= -0.8
             ball.vely *= 0.8
        if ball.x < r:
             ball.x = ball.r
             ball.velx *= -0.8
             ball.vely *= 0.8
        if ball.y < r:
             ball.y = r
             ball.vely *= -0.8
             ball.velx *= 0.8
        
             
        pygame.display.update()
    pygame.quit()
a = int(input("What angle your launching: "))
v = int(input("What speed your launchihng: "))
main(r, HEIGHT - r, a, v, r)