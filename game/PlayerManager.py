import pyxel
import Game

HP_DECLINE_LATE = 5
SCREEN_HEIGHT = 80

class Player:
    def __init__(self):
        self.x = Game.SCREEN_WIDTH // 2
        self.y = Game.SCREEN_HEIGHT - 20
        self.HP = Game.SCREEN_WIDTH
        self.t = 0
        self.isPushed = False
        self.gameover = False
        
    def update(self):
        if(not self.gameover):
            if pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_A) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_LEFT) and self.x > 5:
                self.x -= 1
            if pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_RIGHT) and self.x < Game.SCREEN_WIDTH - 5:
                self.x += 1
            if pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_W) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_UP) and self.y > 5:
                self.y -= 1    
            if pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_DOWN) and self.y < Game.SCREEN_HEIGHT - 5:
                self.y += 1
                
            if self.x < 5:
                self.x = 5
            if self.x > Game.SCREEN_WIDTH - 5:
                self.x = Game.SCREEN_WIDTH - 5
            if self.y < 5:
                self.y = 5
            if self.y > Game.SCREEN_HEIGHT - 5:
                self.y = Game.SCREEN_HEIGHT - 5
                
            if pyxel.btn(pyxel.KEY_Z) or pyxel.btn(pyxel.KEY_M) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_A) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_B):
                self.isPushed = True
                self.t += 1
            else:
                self.isPushed = False
                if(self.t>0):
                    self.t -= 5
                else:
                    self.t = 0
                
            if pyxel.frame_count % HP_DECLINE_LATE == 0:
                self.HP -= 1
                
            if self.HP > Game.SCREEN_WIDTH:
                self.HP = Game.SCREEN_WIDTH
            
    def draw(self):
        if(not self.gameover):
            pyxel.circ(self.x+2,self.y+2,self.t,pyxel.COLOR_BLACK)
            pyxel.rect(0,SCREEN_HEIGHT-1,self.HP,1,pyxel.COLOR_RED)
            pyxel.rect(self.x,self.y,5,5,pyxel.COLOR_BLACK)
            pyxel.rect(self.x+1,self.y+1,3,3,pyxel.COLOR_WHITE)
        else:
            pyxel.rect(self.x,self.y,5,5,pyxel.COLOR_WHITE)
            pyxel.rect(self.x+1,self.y+1,3,3,pyxel.COLOR_RED)
            
class PlayerCheater:
    def __init__(self):
        self.x = Game.SCREEN_WIDTH // 2
        self.y = Game.SCREEN_HEIGHT - 20
        self.HP = Game.SCREEN_WIDTH
        self.t = 0
        self.isPushed = False
        self.gameover = False
    
    def update(self):
        if(not self.gameover):
            if pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_A) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_LEFT) and self.x > 5:
                self.x -= 1
            if pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_RIGHT) and self.x < Game.SCREEN_WIDTH - 5:
                self.x += 1
            if pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_W) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_UP) and self.y > 5:
                self.y -= 1    
            if pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_DPAD_DOWN) and self.y < Game.SCREEN_HEIGHT - 5:
                self.y += 1
                
            if pyxel.btn(pyxel.KEY_Z) or pyxel.btn(pyxel.KEY_M) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_A) or pyxel.btn(pyxel.GAMEPAD1_BUTTON_B):
                self.isPushed = True
                self.t += 1
            else:
                self.isPushed = False
                if(self.t>0):
                    self.t -= 5
                else:
                    self.t = 0
                    
            if self.x < 5:
                self.x = 5
            if self.x > Game.SCREEN_WIDTH - 5:
                self.x = Game.SCREEN_WIDTH - 5
            if self.y < 5:
                self.y = 5
            if self.y > Game.SCREEN_HEIGHT - 5:
                self.y = Game.SCREEN_HEIGHT - 5
                
            if pyxel.frame_count % HP_DECLINE_LATE == 0:
                self.HP -= 0.5
                
            if self.HP > Game.SCREEN_WIDTH:
                self.HP = Game.SCREEN_WIDTH
                
    def draw(self):
        if(not self.gameover):
            pyxel.circ(self.x+2,self.y+2,self.t,pyxel.COLOR_BLACK)
            pyxel.rect(0,SCREEN_HEIGHT-1,self.HP,1,pyxel.COLOR_RED)
            pyxel.rect(self.x,self.y,5,5,pyxel.COLOR_BLACK)
            pyxel.rect(self.x+1,self.y+1,3,3,pyxel.COLOR_WHITE)
        else:
            pyxel.rect(self.x,self.y,5,5,pyxel.COLOR_WHITE)
            pyxel.rect(self.x+1,self.y+1,3,3,pyxel.COLOR_RED)