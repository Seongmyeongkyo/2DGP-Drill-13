from pico2d import *
import common
import random

import game_world


class Ball:
    def __init__(self, start_x=None, start_y=None):
        self.image = load_image('ball21x21.png')
        self.x = random.randrange(50, common.court.w - 50)
        self.y = random.randrange(50, common.court.h - 50)

    def update(self):
        pass

    def draw(self):
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        self.image.draw(sx, sy)

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        if group == 'boy:ball':
            game_world.remove_object(self)
        pass
