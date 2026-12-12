"""
    Project name: ant Defence
    Author:Adhanet Gebretensay
    Purpose:To Store and manage all game configrations.
    Starter code: Path
    Date:11/17/2026

"""


from pathlib import Path
class Settings:
    """ 
        A clss to store all settings.
    """

    def __init__(self):
        self.name: str = 'Ant Defence'
        self.screen_w = 1000
        self.screen_h = 600
        self.FPS = 60
        self.bg_file = Path.cwd()/'Assets'/'images'/'grass.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd()/ 'Assets'/'file'/ 'scores.json'
        self.ant_file = Path.cwd()/'Assets'/'images'/ 'ant.png'
        self.ship_w = 40
        self.ship_h = 60
        self.ship_speed = 5
        self.starting_ship_count = 3
        self.bullet_file = Path.cwd()/'Assets'/'images'/'muzzle_04.png'
        self.laser_sound = Path.cwd()/'Assets'/'sound'/'laser4.ogg'
        self.impact_sound= Path.cwd()/'Assets'/'sound'/'impactSound.mp3'
        self.click_sound = Path.cwd()/'Assets'/'sound'/'click.wav'
        self.bgm_sound = Path.cwd()/'Assets'/'sound'/'bgm.wav'
        self.game_over_sound = Path.cwd()/'Assets'/'sound'/'game_over.wav'
        self.bullet_speed = 7
        self.bullet_w = 350
        self.bullet_h = 88
        self.bullet_amount = 5
        self.alien_file = Path.cwd()/'Assets'/ 'images'/ 'pest.png'
        self.alien_w = 30
        self.alien_h = 30
        self.fleet_speed = 2
        self.fleet_direction = 1
        self.fleet_drop_speed = 40

        self.button_w = 200
        self.button_h = 50
        self.button_color = (92,64,32)
        self.text_color = (255,255,255)
        self.button_font_size = 36
        self.ui_font_name = "Arial"
        self.HUD_font_size = 20
        self.font_file = Path.cwd()/ 'Assets'/'fonts'/'silkscreen'/'silkscreen-Bold.ttf'
        self.life_icon_w = 22
        self.life_icon_h = 22


    def initialize__dynamic_settings(self):
        self.ship_speed = 5
        self.starting_ship_count = 3
        self.bullet_w = 25
        self.bullet_h= 80
        self.bullet_speed = 7
        self.bullet_amount = 5
        self.fleet_speed = 2
        self.fleet_drop_speed = 40
        self.alien_points = 50

    def increase_difficulty(self):
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale




