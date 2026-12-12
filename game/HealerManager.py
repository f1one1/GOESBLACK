import pyxel
import Game

HEALER_APPEND_LATE = 8
MOVEMENT_SPEED0 = 1

class Healer:
    def __init__(self,x,y,index):
        self.x = x
        self.y = y
        self.index = index
        
    def update(self):
        if self.index == 0:
            if pyxel.frame_count % MOVEMENT_SPEED0 == 0:
                self.y += 0.5
            
    def draw(self):
        pyxel.rect(self.x,self.y,1,1,pyxel.COLOR_WHITE)
        
class Healers:
    def __init__(self):
        self.healers = []
        self.gameover = False
        
    def update(self):
        if self.gameover == False:
            for h in self.healers.copy():
                h.update()
                if h.x < 0 or h.x > Game.SCREEN_WIDTH:
                    self.healers.remove(h)
                if h.y < 0 or h.y > Game.SCREEN_HEIGHT:
                    self.healers.remove(h)
                
        if pyxel.frame_count % HEALER_APPEND_LATE == 0:
            self.healers.append(Healer(pyxel.rndi(5,Game.SCREEN_WIDTH-5),0,0))
                
    def draw(self):
        if(not self.gameover):
            for h in self.healers:
                h.draw()