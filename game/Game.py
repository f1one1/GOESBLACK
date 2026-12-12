import pyxel
import Sys
import PlayerManager
import EnemyManager
import HealerManager
import json
import time
import os

SCREEN_WIDTH = 120
SCREEN_HEIGHT = 80

class Game:
    def __init__(self):
        pyxel.init(SCREEN_WIDTH,SCREEN_HEIGHT,title="GOES BLACK",fps=30)
        pyxel.load("Graphic.pyxres",exclude_sounds=True,exclude_musics=True)
        pyxel.load("Music.pyxres",exclude_images=True,exclude_tilemaps=True)
        
        self.save_path = os.path.join(pyxel.user_data_dir("GoesBlack", "GoesBlack"), "save_data.json")
        
        self.scene = "START"
        self.select_sys = Sys.CHOOSINGSYSTEM(2) 
        self.game_sys = Sys.GAMESYSTEM()
        
        self.highscore = 0
        self.maxround = 0
        self.trys = 0
        self.line = 1
        self.column = 1
        self.cheat = False
        
        try:
            with open(self.save_path, "r") as f:
                data = json.load(f)
                if str(data.get("score")).isnumeric():
                    self.highscore = int(data["score"])
                else:
                    self.highscore = 0
                    data["score"] = 0
                    with open(self.save_path, "w") as f:
                        json.dump(data, f)
                if str(data.get("trys")).isnumeric():
                    self.trys = int(data["trys"])
                else:
                    self.trys = 0
                    data["trys"] = 0
                    with open(self.save_path, "w") as f:
                        json.dump(data, f)
                if str(data.get("maxround")).isnumeric():
                    self.maxround = int(data["maxround"])
                else:
                    self.maxround = 1
                    data["maxround"] = 1
                    with open(self.save_path, "w") as f:
                        json.dump(data, f)
        except FileNotFoundError:
            self.highscore = 0
            self.trys = 0
            self.maxround = 1
        
        pyxel.run(self.update,self.draw)
        
    def update(self):
        if self.scene == "START":
            self.START_update()  
        elif self.scene == "GAME":
            self.GAME_update()
        elif self.scene == "GAMEOVER":
            self.GAMEOVER_update()
        elif self.scene == "STAGESELECT":
            self.STAGESELECT_update()
            
    def START_update(self):
        self.select_sys.update()
        
        if self.select_sys.e:
            if self.select_sys.choosing == 1:
                self.game_sys = Sys.GAMESYSTEM("NORMAL")
                self.scene = "GAME"
                # pyxel.playm(0,loop=True)
                pyxel.play(1, 30)
                
            if self.select_sys.choosing == 2:
                pyxel.quit()
    
    def GAME_update(self):
        self.game_sys.update()
        
        if(self.game_sys.enemycheck()):
            if self.game_sys.mode == "CHEAT":
                self.game_sys.player.HP -= 50
            else:
                self.game_sys.player.gameover = True
            
        if(self.game_sys.irisout==0):
            self.trys += 1
            if self.game_sys.score > self.highscore and self.game_sys.practice == False and self.game_sys.mode != "CHEAT":
                self.highscore = self.game_sys.score
            if self.trys >= 30:
                self.select_sys = Sys.CHOOSINGSYSTEM(4)
            else:
                self.select_sys = Sys.CHOOSINGSYSTEM(3)
            data = {"score": self.highscore, "trys": self.trys, "cheat": self.cheat}
            try:
                with open(self.save_path, "r") as f:
                    data = json.load(f)
                    if self.cheat != True:
                        if(data["score"] < self.highscore):
                            data["score"] = self.highscore
                    data["trys"] = self.trys
                    if(data["maxround"] < self.game_sys.round):
                        data["maxround"] = self.game_sys.round
                    with open(self.save_path, "w") as f:
                        json.dump(data, f)
            except FileNotFoundError:
                data["maxround"] = self.game_sys.round
                with open(self.save_path, "w") as f:
                    json.dump(data, f)
            self.cheat = False
            self.scene = "GAMEOVER"
        
        self.game_sys.enemieslist.round = self.game_sys.round
                
        if(self.game_sys.healercheck()):
            self.game_sys.player.HP += 10
            self.game_sys.score += 100
    
    def GAMEOVER_update(self): 
        self.select_sys.update()
        
        if self.game_sys.round > self.maxround:
            self.maxround = self.game_sys.round
           
        if self.select_sys.e and self.select_sys.choosing == 1:
            pre = self.game_sys.round
            self.Reset()
            self.game_sys.round = pre
            self.game_sys.practice = True
            self.select_sys.e = False
        
        if self.select_sys.e and self.select_sys.choosing == 2:
            self.Reset()
            self.select_sys.e = False
        
        if self.select_sys.e and self.select_sys.choosing == 3:
            self.scene = "START"
            self.select_sys = Sys.CHOOSINGSYSTEM(2)
            
        if self.select_sys.e and self.select_sys.choosing == 4:
            self.select_sys.e = False
            self.scene = "STAGESELECT"
            return
            
    def STAGESELECT_update(self):
        if pyxel.btnp(pyxel.KEY_W) or pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_UP):
            if self.line != 1:
                self.line -= 1
        if pyxel.btnp(pyxel.KEY_S) or pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_DOWN):
            if self.column == 1:
                limit = 6 if self.maxround >= 11 else min(self.maxround, 5)
                if self.line < limit:
                    self.line += 1
            if self.column == 2:
                if self.line < self.maxround - 5:
                    self.line += 1
        if pyxel.btnp(pyxel.KEY_A) or pyxel.btnp(pyxel.KEY_LEFT) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_LEFT):
            if self.column != 1:
                self.column -= 1
        if pyxel.btnp(pyxel.KEY_D) or pyxel.btnp(pyxel.KEY_RIGHT) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_RIGHT):
            if self.column != 2:
                if self.line <= self.maxround - 5:
                    self.column += 1
        if (pyxel.btnp(pyxel.KEY_S) or pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_DOWN)) and self.line == 6:
            self.line = 6
            self.column = 1
        if (pyxel.btnp(pyxel.KEY_W) or pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_DPAD_UP)) and self.line == 6:
            self.line = 5
            
        if pyxel.btnp(pyxel.KEY_Z) or pyxel.btnp(pyxel.KEY_M) or pyxel.btnp(pyxel.GAMEPAD1_BUTTON_A):
            print(self.line)
            self.game_sys = Sys.GAMESYSTEM("CHEAT")
            if self.line == 6:
                self.game_sys.round = 10
                self.game_sys.score = Sys.SCORE_BORDER[9]
            else:
                stage = (self.column - 1) * 5 + self.line
                self.game_sys.round = stage
                if stage == 1:
                    self.game_sys.score = 0
                if stage == 2:
                    self.game_sys.score = Sys.SCORE_BORDER[0]
                if stage == 3:
                    self.game_sys.score = Sys.SCORE_BORDER[1]
                if stage == 4:
                    self.game_sys.score = Sys.SCORE_BORDER[2]
                if stage == 5:  
                    self.game_sys.score = Sys.SCORE_BORDER[3]
                if stage == 6:
                    self.game_sys.score = Sys.SCORE_BORDER[4]
                if stage == 7:
                    self.game_sys.score = Sys.SCORE_BORDER[5]
                if stage == 8:
                    self.game_sys.score = Sys.SCORE_BORDER[6]
                if stage == 9:
                    self.game_sys.score = Sys.SCORE_BORDER[7]
                if stage == 10:
                    self.game_sys.score = Sys.SCORE_BORDER[8]
            self.game_sys.practice = False
            self.cheat = True
            self.scene = "GAME"
        
        if self.line > 6:
            self.line = 6
        if self.line < 0:
            self.line = 0
        if self.column > 2:
            self.column = 2
        if self.column < 1:
            self.column = 1
    
    def draw(self):
        if self.scene == "START":
            self.START_draw()
        elif self.scene == "GAME":
            self.GAME_draw()
        elif self.scene == "GAMEOVER":
            self.GAMEOVER_draw()
        elif self.scene == "STAGESELECT":
            self.STAGESELECT_draw()
    
    def START_draw(self):
        pyxel.cls(pyxel.COLOR_WHITE)
        
        pyxel.blt(8,10,0,16,0,94,16,pyxel.COLOR_WHITE)
        
        if self.select_sys.choosing == 1:
            pyxel.rect(38,48,43,9,pyxel.COLOR_ORANGE)
        if self.select_sys.choosing == 2:
            pyxel.rect(38,63,43,9,pyxel.COLOR_ORANGE)
        pyxel.text(40,50,"GAME START",pyxel.COLOR_BLACK)
        pyxel.text(40,65,"GAME END",pyxel.COLOR_BLACK)
        
        pyxel.circ(28,20,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        pyxel.circ(29,20,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        pyxel.circ(28,21,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        pyxel.circ(29,21,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        
        pyxel.text(33,30,"HIGHSCORE:",pyxel.COLOR_BLACK)
        pyxel.text(75,30,f'{self.highscore}',pyxel.COLOR_BLACK)
        
        pyxel.circ(76,20,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        pyxel.circ(77,20,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        pyxel.circ(76,21,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        pyxel.circ(77,21,(pyxel.frame_count % 30)/10,pyxel.COLOR_BLACK)
        
        if self.select_sys.choosing == 1:
            pyxel.blt(80,55,0,8,8,8,8,pyxel.COLOR_WHITE)
        if self.select_sys.choosing == 2:
            pyxel.blt(80,70,0,8,8,8,8,pyxel.COLOR_WHITE)
    
    def GAME_draw(self):
        if(not self.game_sys.gameover):
            pyxel.cls(pyxel.COLOR_WHITE)
        else:
            pyxel.cls(pyxel.COLOR_BLACK)
        
        self.game_sys.draw()
        
        if self.game_sys.practice == False:
            pyxel.text(0,0,f'SCORE:{self.game_sys.score}',pyxel.COLOR_BLACK)
        if self.game_sys.round != 11:
            pyxel.text(SCREEN_WIDTH-35,0,f'ROUND:{self.game_sys.round}',pyxel.COLOR_BLACK)
        else:
            pyxel.text(SCREEN_WIDTH-35,0,f'ROUND:INFINITE',pyxel.COLOR_BLACK)
    
    def GAMEOVER_draw(self):
        pyxel.cls(pyxel.COLOR_BLACK)
        if self.game_sys.round != 11:
            pyxel.text(40,20,"GAME OVER",pyxel.COLOR_WHITE)
        else:
            pyxel.text(30,20,"GAME CLEAR!",pyxel.COLOR_YELLOW)
        pyxel.text(30,3,f'HIGHSCORE = {self.highscore}',pyxel.COLOR_WHITE)

        if self.select_sys.choosing == 1:
            pyxel.rect(38,33,43,9,pyxel.COLOR_PEACH)
        if self.select_sys.choosing == 2:
            pyxel.rect(38,48,43,9,pyxel.COLOR_PEACH)
        if self.select_sys.choosing == 3:
            pyxel.rect(38,63,43,9,pyxel.COLOR_PEACH)
        if self.select_sys.choosing == 4:
            pyxel.rect(98,73,43,9,pyxel.COLOR_PEACH)
        
        pyxel.text(40,35,"PRACTICE",pyxel.COLOR_WHITE)
        pyxel.text(40,50,"RESTART",pyxel.COLOR_WHITE)
        pyxel.text(40,65,"TO TITLE",pyxel.COLOR_WHITE)
        if self.trys >= 30:
            pyxel.text(100,75,"CHEAT",pyxel.COLOR_WHITE)
        
        if self.select_sys.choosing == 1:
            pyxel.blt(80,35,0,8,8,8,8,pyxel.COLOR_WHITE)
        if self.select_sys.choosing == 2:
            pyxel.blt(80,55,0,8,8,8,8,pyxel.COLOR_WHITE)
        if self.select_sys.choosing == 3:
            pyxel.blt(80,70,0,8,8,8,8,pyxel.COLOR_WHITE)
    
    def STAGESELECT_draw(self):
        pyxel.cls(pyxel.COLOR_WHITE)
        pyxel.text(35,10,"STAGE SELECT",pyxel.COLOR_BLACK)
        if self.maxround >= 1:
            if self.line == 1 and self.column == 1:
                pyxel.rect(28,18,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(30,20,"1",pyxel.COLOR_BLACK)
        if self.maxround >= 2:
            if self.line == 2 and self.column == 1:
                pyxel.rect(28,28,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(30,30,"2",pyxel.COLOR_BLACK)
        if self.maxround >= 3:
            if self.line == 3 and self.column == 1:
                pyxel.rect(28,38,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(30,40,"3",pyxel.COLOR_BLACK)
        if self.maxround >= 4:
            if self.line == 4 and self.column == 1:
                pyxel.rect(28,48,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(30,50,"4",pyxel.COLOR_BLACK)
        if self.maxround >= 5:
            if self.line == 5 and self.column == 1:
                pyxel.rect(28,58,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(30,60,"5",pyxel.COLOR_BLACK)
        if self.maxround >= 6:
            if self.line == 1 and self.column == 2:
                pyxel.rect(78,18,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(80,20,"6",pyxel.COLOR_BLACK)
        if self.maxround >= 7:
            if self.line == 2 and self.column == 2:
                pyxel.rect(78,28,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(80,30,"7",pyxel.COLOR_BLACK)
        if self.maxround >= 8:
            if self.line == 3 and self.column == 2:
                pyxel.rect(78,38,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(80,40,"8",pyxel.COLOR_BLACK)
        if self.maxround >= 9:
            if self.line == 4 and self.column == 2:
                pyxel.rect(78,48,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(80,50,"9",pyxel.COLOR_BLACK)
        if self.maxround >= 10:
            if self.line == 5 and self.column == 2:
                pyxel.rect(78,58,12,8,pyxel.COLOR_ORANGE)
            pyxel.text(80,60,"10",pyxel.COLOR_BLACK)
        if self.maxround >= 11:
            if self.line == 6:
                pyxel.rect(28,68,62,8,pyxel.COLOR_ORANGE)
            pyxel.text(30,70,"INFINITE",pyxel.COLOR_BLACK)
        
    def Reset(self):
        self.game_sys = Sys.GAMESYSTEM()
        self.game_sys.player.HP = SCREEN_WIDTH
        self.scene = "GAME"
    
if __name__ == '__main__':
    Game()