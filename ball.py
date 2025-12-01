from pico2d import *
import common
import random

class Ball:
    def __init__(self):
        self.image = load_image('ball21x21.png')
        self.x = random.randrange(50, common.court.w - 50)
        self.y = random.randrange(50, common.court.h - 50)

    def update(self):
        pass

    def draw(self):
        self.image.draw(self.x, self.y)