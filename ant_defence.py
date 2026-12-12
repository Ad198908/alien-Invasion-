"""
    Project name: Ant Defence
    Author:Adhanet Gebretensay
    Purpose:To build agame that has movement , defending, and enemies.
    Starter code: Window setup,and game loop.
    Date:11/17/2026

"""

import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ant import Ant
from arsenal import Arsenal
#from alien import Alien
from alien_fleet import Alienfleet
#from time import sleep
from button import Button
from hud import HUD


class AntDefence:
    """
      A class to manage game assets resorces, and beheavior.
    """
    def __init__(self):

        pygame.init()
        self.settings = Settings()
        self.settings.initialize__dynamic_settings()
       

        self.screen = pygame.display.set_mode((self.settings.screen_w,self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)
        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg,(self.settings.screen_w,self.settings.screen_h))
        self.game_stats = GameStats(self)
        self.HUD = HUD(self)                                
        #self.HUD = HUD(self)
        
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound= pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)

        self.impact_sound= pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.7)
        
        self.click_sound = pygame.mixer.Sound(self.settings.click_sound)
        self.click_sound.set_volume(0.7)
        pygame.mixer.music.set_volume(0.45)


        self.ant = Ant(self, Arsenal(self))
        self.alien_fleet = Alienfleet(self)
        self.alien_fleet.create_fleet()

        self.play_button = Button(self, 'Play')
        self.game_active = False
        pygame.mouse.set_visible(True)
        # self.alien = Alien(self,10 ,10)

    def run_game(self):
        while self.running:
            self._check_events()
            if self.game_active:  
                self.ant.update()
                self.alien_fleet.update_fleet()
                self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_collisions(self):
        # check collisions for ship
        if self.ant.check_collisions(self.alien_fleet.fleet):
            self._check_game_status()
         
         #  subtract one life if possible
         
        #check collisions for aliens and bottom of screen
        if self.alien_fleet.check_fleet_bottom():
            self._check_game_status()
        
        #check collisions of projectiles and aliens
        collisions = self.alien_fleet.check_collisions(self.ant.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
            # self.impact_sound.fadeout(500)
            self.game_stats.update(collisions)
            self.HUD.update_scores()

        if self.alien_fleet.check_destroyed_status():
           
           self._reset_level()
           self.settings.increase_difficulty()
           # update game status level
           self.game_stats.update_level()
           # update HUD view
           self.HUD.update_level()
           self._play_bgm()

    def _check_game_status(self):
        self.game_stats.ships_left -= 1
        
        if  self.game_stats.ships_left > 0:
            self._reset_level()
            self.HUD.update_scores()
            #sleep(0.5)
        else:
            self.game_active = False
            self.game_stats.save_scores()
            self._play_game_over_music()
            pygame.mouse.set_visible(True)
    
    
    def _reset_level(self):
        self.ant.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()
    
    def _play_bgm(self):
        pygame.mixer.music.load(self.settings.bgm_sound)
        pygame.mixer.music.play(-1)


    def _play_game_over_music(self):
        pygame.mixer.music.stop()
        pygame.mixer.music.load(self.settings.game_over_sound)
        pygame.mixer.music.play(-1)

    def restart_game(self):
        self.settings.initialize__dynamic_settings()
        # reset Game stats
        self.game_stats.reset_stats()
        # update HUD scores
        self.HUD.update_scores()
        self._reset_level()
        self.ant._center_ship()
        self.game_active = True
        pygame.mouse.set_visible(False)
        self.HUD.update_level()
        self._play_bgm()

         
    def _update_screen(self):
        self.screen.blit(self.bg,(0,0))
        self.ant.draw()
        self.alien_fleet.draw()
        #draw Hud
        self.HUD.draw()

        if not self.game_active:
            self.play_button.draw()
            pygame.mouse.set_visible(True)

        pygame.display.flip()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                self.game_stats.save_scores()
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and self.game_active == True:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                 self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked()

    def _check_button_clicked(self):
        mouse_pos = pygame.mouse.get_pos()
        if not self.game_active and self.play_button.check_clicked(mouse_pos):
            self.click_sound.play()
            self.restart_game()


    def _check_keyup_events(self,event):
        if event.key == pygame.K_RIGHT:
            self.ant.moving_right = False
        elif event.key  == pygame.K_LEFT:
            self.ant.moving_left = False
        

    def _check_keydown_events(self,event):
        if event.key == pygame.K_RIGHT:
            self.ant.moving_right = True
        elif event.key  == pygame.K_LEFT:
            self.ant.moving_left = True
        elif event.key == pygame.K_SPACE:
            if self.ant.fire():
                self.laser_sound.play()
                # self.laser_sound.fadeout(250)

               
        elif event.key  == pygame.K_q:
            self.running = False
            self.game_stats.save_scores()

            pygame.quit()
            sys.exit()

             
            


if __name__ == '__main__':
    game = AntDefence()
    game.run_game()
    

    



