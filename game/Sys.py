import pyxel
import EnemyManager
import PlayerManager
import HealerManager
import time

SOUND_EFFECT = 3
GET_SE = 0

SCORE_BORDER = [1500,3000,5000,6000,7000,8500,10000,14000,15000,17000]

class GAMESYSTEM:
    def __init__(self,mode="NORMAL"):
        self.score = 0
        self.round = 1
        self.mode = mode
        self.gameover = False
        self.practice = False
        
        self.irisout = 400
        
        self.player = PlayerManager.Player()
        if mode == "CHEAT":
            self.player = PlayerManager.PlayerCheater()
        self.enemieslist = EnemyManager.Enemies(self.player)
        self.healerslist = HealerManager.Healers()
        
    def update(self):
        self.player.update()
        self.enemieslist.update()
        self.healerslist.update()
        
        if self.gameover == False:
            self.score += 1
        
        if(self.gameover):
            self.GameOver()
        if self.practice == False:   
            if self.score >= SCORE_BORDER[0]:
                self.round = 2
                
            if self.score >= SCORE_BORDER[1]:
                self.round = 3
                
            if self.score >= SCORE_BORDER[2]:
                self.round = 4
                
            if self.score >= SCORE_BORDER[3]:
                self.round = 5
                
            if self.score >= SCORE_BORDER[4]:
                self.round = 6
                
            if self.score >= SCORE_BORDER[5]:
                self.round = 7
                
            if self.score >= SCORE_BORDER[6]:
                self.round = 8
                
            if self.score >= SCORE_BORDER[7]:
                self.round = 9
                
            if self.score >= SCORE_BORDER[8]:
                self.round = 10
                
            if self.score >= SCORE_BORDER[9]:
                self.round = 11
                   
        if(self.player.HP <= 0):
            self.gameover = True
        
        if(self.gameover):
            if(self.irisout > 10):
                self.irisout -= 10
            else:
                time.sleep(1)
                self.irisout = 0

        
    def draw(self):
        if(self.gameover):
            pyxel.circ(self.player.x,self.player.y,self.irisout,pyxel.COLOR_WHITE)
        
        self.player.draw()
        self.enemieslist.draw()
        self.healerslist.draw()
        
    def enemycheck(self):
        for e in self.enemieslist.enemies:
            if self.player.x + 1 <= e.x <= self.player.x + 3 and self.player.y + 1 <= e.y <= self.player.y + 3:
                if self.mode == "CHEAT":
                    self.enemieslist.enemies.remove(e)
                else:
                    self.gameover = True
                return True
            
    def healercheck(self):
        for h in self.healerslist.healers.copy():
            if self.player.x <= h.x <= self.player.x + 4 and self.player.y <= h.y <= self.player.y + 4:
                self.healerslist.healers.remove(h)
                pyxel.play(1, 30)
                return True
            
    def GameOver(self):
        self.gameover = True
        self.player.gameover = True
        self.enemieslist.gameover = True
        self.healerslist.gameover = True
        
class CHOOSINGSYSTEM():
    def __init__(self,n):
        self.choosing = 1
        self.mode = n
        self.e = False
        
    def operate(self):
        if pyxel.btnp(pyxel.KEY_W) or pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.KEY_A) or pyxel.btnp(pyxel.KEY_LEFT) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_UP) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_LEFT):
            if self.choosing != 1:
                self.choosing -= 1
        if pyxel.btnp(pyxel.KEY_S) or pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_D) or pyxel.btnp(pyxel.KEY_RIGHT) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_DOWN) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_RIGHT):
            if self.choosing != self.mode:
                self.choosing += 1
                
    def enter(self):
        if pyxel.btnp(pyxel.KEY_Z) or pyxel.btnp(pyxel.KEY_M) or pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_A) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_B):
            self.e = True
        
    def update(self):
        self.operate()
        self.enter()