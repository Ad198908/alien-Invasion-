import pygame
from typing import TYPE_CHECKING
from alien import Alien

if TYPE_CHECKING:
    from ant_defence import AntDefence
    from arsenal import Arsenal
    
class Alienfleet:
    def __init__(self,game: 'AntDefence'):

        # self.create_fleet ()
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()

    def create_fleet(self):
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
       # screen_w = self.settings.screen_w
        #screen_h = self.settings.screen_h

        #fleet_w,fleet_h = self.calculate_fleet_size(alien_w, screen_w, alien_h, screen_h)

        #x_offset, y_offset = self.calculate_offsets(alien_w, alien_h, screen_w, fleet_w, fleet_h)



        self._create_wedge_fleet(alien_w, alien_h )#fleet_w, fleet_h, x_offset, y_offset)

    def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
        for row in range(fleet_h):
          for col in range(fleet_w):
            current_x = alien_w * col + x_offset
            current_y = alien_h * row + y_offset
            if col % 2 == 0 or row % 2 == 0:
                continue
            self._create_alien(current_x, current_y)

    def _create_wedge_fleet(self, alien_w, alien_h):
        pests_in_row = [1,3,5,7,8,9]
        middle = self.settings.screen_w //2
        y = 50
        gap = 7
        for how_many in pests_in_row:
            self._add_centered_row(how_many, y, alien_w, middle 
            )
            y = y + alien_h + gap
    def _add_centered_row(self, how_many, y, alien_w, middle):
        row_width = how_many *alien_w
        first_x = middle -(row_width //2)
        for n in range(how_many):
            x = first_x + (n*alien_w)
            self._create_alien(x,y)
    
         

    def calculate_offsets(self, alien_w, alien_h, screen_w, fleet_w, fleet_h):
        half_screen = self.settings.screen_h//2

        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h
        x_offset = int((screen_w - fleet_horizontal_space)//2)
        y_offset = int((half_screen - fleet_vertical_space)//2)
        return x_offset,y_offset

    def calculate_fleet_size(self,alien_w, screen_w,alien_h, screen_h):

        fleet_w = (screen_w//alien_w)
        fleet_h = ((screen_h/2)// alien_h)

        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2
        if fleet_h % 2 == 0:
            fleet_h -= 2
        else:
            fleet_h -= 2
         
        return int(fleet_w),int(fleet_h)

    def _create_alien(self,current_x: int,current_y:int):
        new_alien = Alien(self,current_x, current_y)

        self.fleet.add(new_alien)

    def _check_fleet_edges(self):
        alien: 'Alien'
        for alien in self.fleet:
            if alien.check_edges():
              self._drop_alien_fleet()
              self.fleet_direction *= -1
              for member in self.fleet:
                member.flip_image()
                member.x += self.settings.fleet_speed * self.fleet_direction
                member.rect.x = member.x
              break
    

    def _drop_alien_fleet(self):
         for alien in self.fleet:
            # print('here')
             
            alien.y += self.fleet_drop_speed
             
    def update_fleet(self):
        self._check_fleet_edges()
        self.fleet.update()

    def draw(self):
        alien:'Alien'
        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, other_group):
        return pygame.sprite.groupcollide(self.fleet, other_group,True, True)
    
    def check_fleet_bottom(self):
        alien: 'Alien'
        for alien in self.fleet:
           if alien.rect.bottom >= self.settings.screen_h:
                return True
        return False
    def check_destroyed_status(self):
        return not self.fleet
           # return True
        #return False
    

    


    

    