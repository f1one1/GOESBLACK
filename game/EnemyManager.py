import pyxel
import Game
import PlayerManager

ENEMY_APPEND_LATE = 10

MOVEMENT_SPEED0 = 1.5
MOVEMENT_SPEED1 = 2
MOVEMENT_SPEED2 = 2
MOVEMENT_SPEED3 = 0.5
MOVEMENT_SPEED4 = 1
MOVEMENT_SPEED5 = 0.0625
MOVEMENT_SPEED6 = 2
MOVEMENT_SPEED7 = 1.5
MOVEMENT_SPEED8 = 1
MOVEMENT_SPEED9 = 1
MOVEMENT_SPEED10 = 1
MOVEMENT_SPEED11 = 1
MOVEMENT_SPEED12 = 1
MOVEMENT_SPEED15 = 2
MOVEMENT_SPEED16 = 2
MOVEMENT_SPEED17 = 2
MOVEMENT_SPEED18 = 2

class Enemy:
    def __init__(self,x,y,move_index):
        self.x = x
        self.y = y
        self.time = 0
        self.index = move_index
        self.gameover = False
        self.sign = 0
        self.BOOM_TIME = 0
        
        self.dir = 1
        self.dx = 0
        self.dy = 0
        self.sin = 90
  
        if self.index == 6:
            self.BOOM_TIME5 = pyxel.rndi(40,70)
        if self.index == 15 or self.index == 16:
            self.sin = 1
        if self.index == 17:
            self.dx = pyxel.rndf(-3,3)
            self.dy = pyxel.rndf(1,1.5)
        if self.index == 18:
            self.dx = pyxel.rndf(-3,3)
            self.dy = pyxel.rndf(-1,-1.5)
        
    def update(self):
        if self.sign != 0:
            self.sign = 0
        
        if(not self.gameover):
            if self.index == 0:
                if pyxel.frame_count % MOVEMENT_SPEED0 == 0:
                    self.y += 1
                    
            if self.index == 1:
                if pyxel.frame_count % MOVEMENT_SPEED1 == 0:
                    self.y += 1
                    self.x += self.dir
                    if self.x > Game.SCREEN_WIDTH - 5:
                        self.dir *= -1
                    if self.x < 5:
                        self.dir *= -1    
            if self.index == 2:
                if pyxel.frame_count % MOVEMENT_SPEED2 == 0:
                    self.y += 1
                    self.x -= self.dir
                    if self.x > Game.SCREEN_WIDTH - 5:
                        self.dir *= -1
                    if self.x < 5:
                        self.dir *= -1
                        
            if self.index == 3:
                if pyxel.frame_count % MOVEMENT_SPEED3 == 0:
                    self.y += 1
             
            if self.index == 4:
                if pyxel.frame_count % MOVEMENT_SPEED4 == 0:
                    self.y += 1
                    self.x += pyxel.sin(self.sin)
                    if self.sin == 90:
                        self.dir = -1
                    if self.sin == -90:
                        self.dir = 1
                    if self.dir == 1:
                        self.sin -= 15
                    if self.dir == -1:
                        self.sin += 15
                             
            if self.index == 5:
                if pyxel.frame_count % MOVEMENT_SPEED5 == 0:
                    if self.y > pyxel.rndi(5,15):
                        self.y+=2
                    else:
                        self.y+=1
      
            if self.index == 6:
                if pyxel.frame_count % MOVEMENT_SPEED6 == 0:
                    if(self.time < self.BOOM_TIME5):
                        self.time += 1
                        self.y+=1
                    else:
                        self.sign = 6
                        
            if self.index == 7:
                if pyxel.frame_count % MOVEMENT_SPEED7 == 0:
                    self.x += 1
                    self.y += 1
            if self.index == 8:
                if pyxel.frame_count % MOVEMENT_SPEED7 == 0:
                    self.x += 1
                    self.y -= 1
            if self.index == 9:
                if pyxel.frame_count % MOVEMENT_SPEED7 == 0:
                    self.x -= 1
                    self.y += 1
            if self.index == 10:
                if pyxel.frame_count % MOVEMENT_SPEED7 == 0:
                    self.x -= 1
                    self.y -= 1
            
            if self.index == 11:
                if pyxel.frame_count % MOVEMENT_SPEED8 == 0:
                    self.time += 1
                    self.x += 1
                    self.y += self.time/20
                    
            if self.index == 12:
                if pyxel.frame_count % MOVEMENT_SPEED8 == 0:
                    self.time += 1
                    self.x -= 1
                    self.y += self.time/20
                    
            if self.index == 13:
                if pyxel.frame_count % MOVEMENT_SPEED9 == 0:
                    self.x -= 1
                    
            if self.index == 14:
                if pyxel.frame_count % MOVEMENT_SPEED9 == 0:
                    self.x += 1
                    
            if self.index == 15:
                if pyxel.frame_count % MOVEMENT_SPEED15 == 0:
                    self.y += self.sin
                    self.x += self.dir
                    if self.x > Game.SCREEN_WIDTH - 5 or self.x < 5:
                        self.dir *= -1
                        self.time += 1
                    if self.time != 0 and (self.y > Game.SCREEN_HEIGHT - 5 or self.y < 5):
                        self.sin *= -1
                        self.time += 1
                    if self.time >= 3:
                        self.sign = 15
            if self.index == 16:
                if pyxel.frame_count % MOVEMENT_SPEED16 == 0:
                    self.y += self.sin
                    self.x -= self.dir
                    if self.x > Game.SCREEN_WIDTH - 5 or self.x < 5:
                        self.dir *= -1
                        self.time += 1
                    if self.time != 0 and (self.y > Game.SCREEN_HEIGHT - 5 or self.y < 5):
                        self.sin *= -1
                        self.time += 1
                    if self.time >= 3:
                        self.sign = 16
                        
            if self.index == 17:
                if pyxel.frame_count % MOVEMENT_SPEED17 == 0:
                    self.x += self.dx
                    self.y += self.dy
            if self.index == 18:
                if pyxel.frame_count % MOVEMENT_SPEED18 == 0:
                    self.x += self.dx
                    self.y += self.dy
                    
    
    def draw(self):
        pyxel.rect(self.x,self.y,1,1,pyxel.COLOR_BLACK)
        
class Enemies:
    def __init__(self,Player):
        self.enemies = []
        self.round = 0
        self.gameover = False
        self.player = Player
               
    def update(self):
        if(self.gameover):
            for e in self.enemies:
                e.gameover = True
        else:
            for e in self.enemies.copy():
                e.update()
                if e.sign == 6:
                    self.enemies.append(Enemy(e.x,e.y,7))
                    self.enemies.append(Enemy(e.x,e.y,8))
                    self.enemies.append(Enemy(e.x,e.y,9))
                    self.enemies.append(Enemy(e.x,e.y,10))
                    self.enemies.remove(e)
                if e.sign == 15 or e.sign == 16:
                    self.enemies.remove(e)
                
                if e.x < 0 or e.x > Game.SCREEN_WIDTH:
                    self.enemies.remove(e)
                if e.y < 0 or e.y > Game.SCREEN_HEIGHT:
                    if e in self.enemies:
                        self.enemies.remove(e)
                    
            if pyxel.frame_count % ENEMY_APPEND_LATE == 0:
                if self.round == 1:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,0))
                    
                if self.round == 2:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,pyxel.rndi(1,2)))
                    
                if self.round == 3:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,3))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,3))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,3))
                    
                if self.round == 4:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,4))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,4))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,4))
                    
                if self.round == 5:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,5))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,5))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,5))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,pyxel.rndi(1,2)))
                    
                if self.round == 6:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,6))
                    
                if self.round == 7:
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,11))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,12))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,11))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,12))
                    
                if self.round == 8:
                    self.enemies.append(Enemy(Game.SCREEN_WIDTH,pyxel.rndi(0,Game.SCREEN_HEIGHT),13))
                    self.enemies.append(Enemy(0,pyxel.rndi(0,Game.SCREEN_HEIGHT),14))
                    self.enemies.append(Enemy(pyxel.rndi(0,Game.SCREEN_WIDTH),0,3))
                    
                if self.round == 9:
                    self.enemies.append(Enemy(pyxel.rndi(5,Game.SCREEN_WIDTH-5),0,15))
                    self.enemies.append(Enemy(pyxel.rndi(5,Game.SCREEN_WIDTH-5),0,16))
                    
                if self.round == 10:
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH),0,17))
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH),0,17))
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH-5),Game.SCREEN_HEIGHT,18))
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH-5),Game.SCREEN_HEIGHT,18))
                
                if self.round == 11:
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH),0,pyxel.rndi(0,15)))
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH),0,pyxel.rndi(0,15)))
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH),0,pyxel.rndi(0,15)))
                    self.enemies.append(Enemy(pyxel.rndi(6,Game.SCREEN_WIDTH),0,pyxel.rndi(0,15)))
                    
                
    def draw(self):
        for e in self.enemies:
            e.draw()