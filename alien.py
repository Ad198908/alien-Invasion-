"""
    Project name: Alien Invation Game
    Author:Adhanet Gebretensay
    Purpose:To define the bullet class and managed.
    Date:10/20/2026

"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import Alienfleet

class Alien(Sprite):
    """ A class to manage bullets and fired from the ship."""

    def __init__(self, fleet:'Alienfleet', x: float, y: float):
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.image = pygame.image.load(self.settings.  alien_file)
        self.image = pygame.transform.scale(self.image, (self.settings.alien_w, self.settings.alien_h)
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y 
        self.y = float(self.rect.y)
        self.x = float(self.rect.x)
       # self.rect.midtop = game.ship.rect.midtop
        #self.y = float(self.rect.y)
    def update(self):
        temp_speed = self.settings.fleet_speed
       # if self.check_edges():
            #self.settings.fleet_direction *= -1
            #self.y += self.settings.fleet_drop_speed

        self.x += temp_speed * self.fleet.fleet_direction
        self.rect.x = self.x
        self.rect.y = self.y

    def flip_image(self):
        """
            Mirror the pest group to flip
        """
        self.image = pygame.transform.flip(self.image, True, False)
    def check_edges(self):
        return(self.rect.right>= self.boundries.right or self.rect.left<= self.boundries.left)
       
    def draw_alien(self):
        self.screen.blit(self.image, self.rect)

        
