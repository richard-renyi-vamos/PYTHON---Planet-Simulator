import pygame
import math
import random

# Constants
WIDTH, HEIGHT = 800, 800
SUN_RADIUS = 30
G = 6.67430e-11  # Universal gravitational constant (for realism, not scaled)
SCALE = 250 / 1.496e+11  # 1AU = 150 million km
TIMESTEP = 3600 * 24  # 1 day in seconds

# Colors
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
COLORS = [(100, 149, 237), (188, 39, 50), (34, 139, 34), (255, 165, 0)]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🌌 Planet Simulator")
font = pygame.font.SysFont("comicsans", 16)

class Planet:
    def __init__(self, x, y, radius, color, mass, name=""):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.mass = mass
        self.name = name

        self.orbit = []
        self.distance_to_sun = 0

        self.x_vel = 0
        self.y_vel = 0

    def draw(self, screen):
        x = self.x * SCALE + WIDTH / 2
        y = self.y * SCALE + HEIGHT / 2

        if len(self.orbit) > 2:
            updated_points = []
            for point in self.orbit:
                px, py = point
                px = px * SCALE + WIDTH / 2
                py = py * SCALE + HEIGHT / 2
                updated_points.append((px, py))
            pygame.draw.lines(screen, self.color, False, updated_points, 1)

        pygame.draw.circle(screen, self.color, (int(x), int(y)), self.radius)

        if self.name:
            label = font.render(self.name, True, WHITE)
            screen.blit(label, (int(x) - label.get_width() // 2, int(y) - self.radius - 10))

    def attraction(self, other):
        dx = other.x - self.x
        dy = other.y - self.y
        distance = math.sqrt(dx ** 2 + dy ** 2)

        if distance == 0:
            return 0, 0

        force = G * self.mass * other.mass / distance ** 2
        theta = math.atan2(dy, dx)
        force_x = math.cos(theta) * force
        force_y = math.sin(theta) * force
        return force_x, force_y

    def update_position(self, planets):
        total_fx = total_fy = 0
        for planet in planets:
            if self == planet:
                continue
            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        self.x_vel += total_fx / self.mass * TIMESTEP
        self.y_vel += total_fy / self.mass * TIMESTEP

        self.x += self.x_vel * TIMESTEP
        self.y += self.y_vel * TIMESTEP
        self.orbit.append((self.x, self.y))


def main():
    run = True
    clock = pygame.time.Clock()

    sun = Planet(0, 0, SUN_RADIUS, YELLOW, 1.98892 * 10**30, "Sun")
    sun.x_vel = 0
    sun.y_vel = 0

    earth = Planet(-1 * 1.496e+11, 0, 8, COLORS[0], 5.9742 * 10**24, "Earth")
    earth.y_vel = 29.783 * 1000

    mars = Planet(-2.279e+11, 0, 6, COLORS[1], 6.39 * 10**23, "Mars")
    mars.y_vel = 24.077 * 1000

    venus = Planet(1.082e+11, 0, 7, COLORS[2], 4.867 * 10**24, "Venus")
    venus.y_vel = -35.02 * 1000

    planets = [sun, earth, mars, venus]

    while run:
        clock.tick(60)
        screen.fill((0, 0, 20))  # Dark space background

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        for planet in planets:
            planet.update_position(planets)
            planet.draw(screen)

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
