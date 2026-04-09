import random
import arcade

class Labyrinth(arcade.Window):



    def __init__(self):
        
    
        super().__init__(1000,1000,"Labyrinth")
        self.phase=0
        self.set_up0()
        self.block=0
        self.figur=1
        self.fogur=0



    def set_up0(self):
        self.phase = 0

        self.set_up0_active=True
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

 
 
    def set_up1(self):

        self.set_up0_active=False
        self.set_up1_active=True
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

    
        self.block_liste=arcade.SpriteList()
        self.diamant_liste=arcade.SpriteList()
        self.Figur_liste=arcade.SpriteList()
        self.eingang_liste=arcade.SpriteList()
        self.ausgang_liste=arcade.SpriteList()
        self.trank_liste=arcade.SpriteList()
        self.sieg_liste=arcade.SpriteList()


        self.matrix = [[1, 1, 1, 1, 1, 1, 1, 4, 1, 4, 1, 1, 1, 1, 1, 1, 4, 1, 1, 1],
                       [1, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 1, 0, 0, 0, 2, 1, 1, 1],
                       [1, 0, 1, 0, 1, 0, 1, 1, 1, 2, 1, 0, 1, 1, 1, 0, 1, 0, 3, 4],
                       [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1],
                       [4, 2, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 4],
                       [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1],
                       [1, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 4],
                       [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1],
                       [1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 2, 4],
                       [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1],
                       [1, 2, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
                       [1, 1, 0, 1, 2, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1],
                       [1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1],
                       [4, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 3, 1, 1, 1, 1, 0, 4],
                       [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 0, 0, 0, 0, 1],
                       [4, 3, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
                       [1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1],
                       [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1],
                       [4, 5, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 2, 4],
                       [1, 4, 1, 1, 1, 1, 1, 1, 1, 4, 1, 1, 4, 1, 1, 4, 1, 1, 1, 1]]

        # Wandle alle Ausgangskandidaten 4 in normale Wände um, aber sammle die Kandidaten.
        candidate_positions = []
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if self.matrix[i][j] == 4:
                    candidate_positions.append((i, j))
                    self.matrix[i][j] = 1

        #if not candidate_positions:
            # Falls keine expliziten 4 gesetzt sind, kann standardmäßig jede Wand als Auswahl dienen.
            #candidate_positions = [
                #(i, j)
               # for i in range(len(self.matrix))
               # for j in range(len(self.matrix[i]))
              #  if self.matrix[i][j] == 1
         #   ]
#
        if candidate_positions:
            ausgang_i, ausgang_j = random.choice(candidate_positions)
            self.matrix[ausgang_i][ausgang_j] = 4

        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if self.matrix[i][j] == 1:
                        block=arcade.Sprite("Blöcke/Block1.png")
                       
                        if self.block == 1:
                            block.texture = arcade.load_texture("Blöcke/Block1.png")
                    
                        elif self.block == 2:
                            block.texture = arcade.load_texture("Blöcke/Block2.png")
                      
                        elif self.block == 3:
                            block.texture = arcade.load_texture("Blöcke/Block3.png")
                       
                        elif self.block == 4:
                            block.texture = arcade.load_texture("Blöcke/Block4.png")
                        
                        elif self.block == 5:
                            block.texture = arcade.load_texture("Blöcke/Block5.png")

                        block.center_x = j*50+25
                        block.center_y = (19-i)*50+25
                        self.block_liste.append(block)

                if self.matrix[i][j] == 2:
                        self.diamant=arcade.Sprite("diamant.png",0.09)
                        self.diamant.center_x=j*50+25
                        self.diamant.center_y=(19-i)*50+25
                        self.diamant_liste.append(self.diamant)


                if self.matrix[i][j] == 3:
                        trank=arcade.Sprite("Trank.png",0.08)
                        trank.center_x=j*50+25
                        trank.center_y=(19-i)*50+25
                        self.trank_liste.append(trank)


                if self.matrix[i][j] == 4:
                        self.ausgang=arcade.Sprite("Blöcke/Block1.png")
                        self.ausgang.center_x=j*50+25
                        self.ausgang.center_y=(19-i)*50+25
                        self.block_liste.append(self.ausgang)


                if self.matrix[i][j] ==5:
                        fig_map_game = {
                            1: "Figuren/Killua.png",
                            2: "Figuren/link.png",
                            3: "Figuren/Gelb.png",
                            4: "Figuren/Fizzaroli.png",
                            5: "Figuren/Cloud.png",
                        }
                        path = fig_map_game.get(getattr(self, "figur", 1), "Figuren/Killua.png")
                        self.Figur = arcade.Sprite(path)
                        self.Figur.texture.use_bilinear_filter = True
                        self.Figur.scale = 40 / self.Figur.texture.height
                        self.Figur.center_x = j*50+25
                        self.Figur.center_y = (19-i)*50+25
                        self.Figur_liste.append(self.Figur)

        self.sieg=arcade.Sprite("Sieg.png")
        self.sieg.center_x=500
        self.sieg.center_y=475
        self.sieg_liste.append(self.sieg)

        self.physiks_engine = arcade.PhysicsEngineSimple(self.Figur, self.block_liste)
        self.punkte=0
        self.time=0.0
        self.geschwindigkeitp=2
        self.geschwindigkeitm=-2



    def set_up2(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=True
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

   
   
    def set_up3(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=True
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

        self.block_1=arcade.SpriteList()

        block1=arcade.Sprite("Blöcke/Block1.png",10)
        block1.center_x=500
        block1.center_y=600
        self.block_1.append(block1)

   
   
    def set_up4(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=True
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

        self.block_2=arcade.SpriteList()

        block2=arcade.Sprite("Blöcke/Block2.png",10)
        block2.center_x=500
        block2.center_y=600
        self.block_2.append(block2)

   
   
    def set_up5(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=True
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False
        self.block_3=arcade.SpriteList()

        block3=arcade.Sprite("Blöcke/Block3.png",10)
        block3.center_x=500
        block3.center_y=600
        self.block_3.append(block3)

    
    
    def set_up6(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=True
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

        self.block_4=arcade.SpriteList()

        block4=arcade.Sprite("Blöcke/Block4.png",10)
        block4.center_x=500
        block4.center_y=600
        self.block_4.append(block4)

   
   
    def set_up7(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=True
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

        self.block_5=arcade.SpriteList()

        block5=arcade.Sprite("Blöcke/Block5.png",10)
        block5.center_x=500
        block5.center_y=600
        self.block_5.append(block5)

    
    
    def set_up8(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=True
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

        self.figur_1=arcade.SpriteList()

        figur1=arcade.Sprite("Figuren/Killua.png",0.6)
        figur1.center_x=500
        figur1.center_y=600
        self.figur_1.append(figur1)
        self.figur = 1

   
   
    def set_up9(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=True
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=False

        self.figur_2=arcade.SpriteList() 

        figur2=arcade.Sprite("Figuren/link.png",0.2)
        figur2.center_x=500
        figur2.center_y=600
        self.figur_2.append(figur2)
        self.figur = 2
   
   
    def set_up10(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=True
        self.set_up11_active=False
        self.set_up12_active=False

        self.figur_3=arcade.SpriteList() 

        figur3=arcade.Sprite("Figuren/Gelb.png",1.2)
        figur3.center_x=500
        figur3.center_y=600
        self.figur_3.append(figur3)
        self.figur = 3

  
  
    def set_up11(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=True
        self.set_up12_active=False

        self.figur_4=arcade.SpriteList() 

        figur4=arcade.Sprite("Figuren/Fizzaroli.png",1.4)
        figur4.center_x=500
        figur4.center_y=600
        self.figur_4.append(figur4)
        self.figur = 4
 
   
   
    def set_up12(self):

        self.set_up0_active=False
        self.set_up1_active=False
        self.set_up2_active=False
        self.set_up3_active=False
        self.set_up4_active=False
        self.set_up5_active=False
        self.set_up6_active=False
        self.set_up7_active=False
        self.set_up8_active=False
        self.set_up9_active=False
        self.set_up10_active=False
        self.set_up11_active=False
        self.set_up12_active=True
        self.figur_5=arcade.SpriteList() 

        figur5=arcade.Sprite("Figuren/Cloud.png",0.7)
        figur5.center_x=500
        figur5.center_y=600
        self.figur_5.append(figur5)
        self.figur = 5



    def update_current_preview_texture(self):

        preview = None
        texture_path = None

        if self.phase in range(3, 8):
            if not hasattr(self, "block"):
                return
            if self.block not in (1, 2, 3, 4, 5):
                return
            texture_path = f"Blöcke/Block{self.block}.png"
            if self.phase == 3 and hasattr(self, "block_1") and len(self.block_1) > 0:
                preview = self.block_1[0]
            elif self.phase == 4 and hasattr(self, "block_2") and len(self.block_2) > 0:
                preview = self.block_2[0]
            elif self.phase == 5 and hasattr(self, "block_3") and len(self.block_3) > 0:
                preview = self.block_3[0]
            elif self.phase == 6 and hasattr(self, "block_4") and len(self.block_4) > 0:
                preview = self.block_4[0]
            elif self.phase == 7 and hasattr(self, "block_5") and len(self.block_5) > 0:
                preview = self.block_5[0]
        elif self.phase in range(8, 13):
            if not hasattr(self, "figur"):
                return
            if self.figur not in (1, 2, 3, 4, 5):
                return
            fig_map = {
                1: "Figuren/Killua.png",
                2: "Figuren/link.png",
                3: "Figuren/Gelb.png",
                4: "Figuren/Fizzaroli.png",
                5: "Figuren/Cloud.png",
            }
            texture_path = fig_map[self.figur]
            if self.phase == 8 and hasattr(self, "figur_1") and len(self.figur_1) > 0:
                preview = self.figur_1[0]
            elif self.phase == 9 and hasattr(self, "figur_2") and len(self.figur_2) > 0:
                preview = self.figur_2[0]
            elif self.phase == 10 and hasattr(self, "figur_3") and len(self.figur_3) > 0:
                preview = self.figur_3[0]
            elif self.phase == 11 and hasattr(self, "figur_4") and len(self.figur_4) > 0:
                preview = self.figur_4[0]
            elif self.phase == 12 and hasattr(self, "figur_5") and len(self.figur_5) > 0:
                preview = self.figur_5[0]
        else:
            return
        if preview is None or texture_path is None:
            return
        try:
            tex = arcade.load_texture(texture_path)
        except Exception as e:
            print(f"could not load texture {texture_path}: {e}")
            return
        preview.texture = tex
        print(f"preview sprite updated to {texture_path}")



    def on_key_press(self, symbol, modifiers):
        if self.phase == 1:
            if symbol == arcade.key.UP:
                self.Figur.change_y = self.geschwindigkeitp

            if symbol == arcade.key.RIGHT:
                self.Figur.change_x = self.geschwindigkeitp

            if symbol == arcade.key.DOWN:
                self.Figur.change_y = self.geschwindigkeitm

            if symbol == arcade.key.LEFT:
                self.Figur.change_x = self.geschwindigkeitm

            if symbol == arcade.key.W:
                self.Figur.change_y = self.geschwindigkeitp

            if symbol == arcade.key.D:
                self.Figur.change_x = self.geschwindigkeitp

            if symbol == arcade.key.S:
                self.Figur.change_y = self.geschwindigkeitm
        
            if symbol == arcade.key.A:
                self.Figur.change_x = self.geschwindigkeitm

        if symbol == arcade.key.Q:
            arcade.close_window()

        if symbol == arcade.key.H:
            self.set_up0()
            self.phase = 0

        if symbol == arcade.key.R:
            self.set_up1()


        
    def on_key_release(self, symbol, modifiers):
            if symbol == arcade.key.UP:
                self.Figur.change_y = 0

            if symbol == arcade.key.RIGHT:
                self.Figur.change_x = 0

            if symbol == arcade.key.DOWN:
                self.Figur.change_y = 0

            if symbol == arcade.key.LEFT:
                self.Figur.change_x = 0
    
            if symbol == arcade.key.W:
                self.Figur.change_y = 0

            if symbol == arcade.key.D:
                self.Figur.change_x = 0

            if symbol == arcade.key.S:
                self.Figur.change_y = 0

            if symbol == arcade.key.A:
                self.Figur.change_x = 0

    def on_update(self, delta_time):
        if self.phase==1:
            if self.Figur.center_x<=1001 and self.Figur.center_y<=1001 and self.Figur.center_x>=1 and self.Figur.center_y>=1:
                self.Figur_liste.update()
                self.physiks_engine.update()
                self.ausgang_liste.update()
                self.trank_liste.update()
                diamant_liste=arcade.check_for_collision_with_list(self.Figur,self.diamant_liste)
                trank_hitliste=arcade.check_for_collision_with_list(self.Figur,self.trank_liste)
                self.time += delta_time

                for self.diamant in diamant_liste:
                    self.diamant.kill()
                    self.punkte+=1

                    if self.punkte==9:
                       self.block_liste.remove(self.ausgang)

                for trank in trank_hitliste:
                    trank.kill()
                    self.geschwindigkeitp= self.geschwindigkeitp*2
                    self.geschwindigkeitm= self.geschwindigkeitm*2


    def on_mouse_press(self, x, y, button, modifiers):
        if self.phase == 0 and self.set_up0_active:
            if x in range(325,660) and y in range(755,820):
                self.set_up1()
                self.phase=1

            if x in range(220,775) and y in range(560,620):
                self.set_up2()
                self.phase=2

            if x in range(300,690) and y in range(360,440):
                self.set_up3()
                self.phase=3

            if x in range(285,705) and y in range(160,225):
                self.set_up8()
                self.phase=8
                
        
        if self.phase ==2 and self.set_up2_active:
            if x in range(865,910) and y in range(0,100):
                self.set_up0()
                self.phase=0


        if self.phase ==3 and self.set_up3_active:
            if x in range (140,160) and y in range(20,45):
                self.set_up3()
                self.phase=3
                self.block=1

            if x in range (190,210) and y in range(20,45):
                self.set_up4()
                self.phase=4
                self.block=2

            if x in range (240,260) and y in range(20,45):
                self.set_up5()
                self.phase=5
                self.block=3

            if x in range (290,310) and y in range(20,45):
                self.set_up6()
                self.phase=6
                self.block=4
            
            if x in range (340,360) and y in range(20,45):
                self.set_up7()
                self.phase=7
                self.block=5

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range(300,700) and y in range(100,250):
                self.update_current_preview_texture()


        if self.phase ==4 and self.set_up4_active:
            if x in range (140,160) and y in range(20,45):
                self.set_up3()
                self.phase=3
                self.block=1
                self.update_current_preview_texture()

            if x in range (190,210) and y in range(20,45):
                self.set_up4()
                self.phase=4
                self.block=2
                self.update_current_preview_texture()

            if x in range (240,260) and y in range(20,45):
                self.set_up5()
                self.phase=5
                self.block=3
                self.update_current_preview_texture()

            if x in range (290,310) and y in range(20,45):
                self.set_up6()
                self.phase=6
                self.block=4
                self.update_current_preview_texture()

            if x in range (340,360) and y in range(20,45):
                self.set_up7()
                self.phase=7
                self.block=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range(300,700) and y in range(100,250):
                self.update_current_preview_texture()


        if self.phase == 5 and self.set_up5_active:
            if x in range (140,160) and y in range(20,45):
                self.set_up3()
                self.phase=3
                self.block=1
                self.update_current_preview_texture()

            if x in range (190,210) and y in range(20,45):
                self.set_up4()
                self.phase=4
                self.block=2
                self.update_current_preview_texture()

            if x in range (240,260) and y in range(20,45):
                self.set_up5()
                self.phase=5
                self.block=3
                self.update_current_preview_texture()

            if x in range (290,310) and y in range(20,45):
                self.set_up6()
                self.phase=6
                self.block=4
                self.update_current_preview_texture()

            if x in range (340,360) and y in range(20,45):
                self.set_up7()
                self.phase=7
                self.block=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range(300,700) and y in range(100,250):
                self.update_current_preview_texture()

        
        if self.phase == 6 and self.set_up6_active:
            if x in range (140,160) and y in range(20,45):
                self.set_up3()
                self.phase=3
                self.block=1
                self.update_current_preview_texture()

            if x in range (190,210) and y in range(20,45):
                self.set_up4()
                self.phase=4
                self.block=2
                self.update_current_preview_texture()

            if x in range (240,260) and y in range(20,45):
                self.set_up5()
                self.phase=5
                self.block=3
                self.update_current_preview_texture()

            if x in range (290,310) and y in range(20,45):
                self.set_up6()
                self.phase=6
                self.block=4
                self.update_current_preview_texture()

            if x in range (340,360) and y in range(20,45):
                self.set_up7()
                self.phase=7
                self.block=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range(300,700) and y in range(100,250):
                self.update_current_preview_texture()


        if self.phase == 7 and self.set_up7_active:
            if x in range (140,160) and y in range(20,45):
                self.set_up3()
                self.phase=3
                self.block=1
                self.update_current_preview_texture()

            if x in range (190,210) and y in range(20,45):
                self.set_up4()
                self.phase=4
                self.block=2
                self.update_current_preview_texture()

            if x in range (240,260) and y in range(20,45):
                self.set_up5()
                self.phase=5
                self.block=3
                self.update_current_preview_texture()

            if x in range (290,310) and y in range(20,45):
                self.set_up6()
                self.phase=6
                self.block=4
                self.update_current_preview_texture()

            if x in range (340,360) and y in range(20,45):
                self.set_up7()
                self.phase=7
                self.block=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range(300,700) and y in range(100,250):
                self.update_current_preview_texture()

       
        if self.phase == 8 and self.set_up8_active:
            if x in range (165,185) and y in range(20,45):
                self.set_up8()
                self.phase=8
                self.figur=1
                self.update_current_preview_texture()

            if x in range (215,235) and y in range(20,45):
                self.set_up9()
                self.phase=9
                self.figur=2
                self.update_current_preview_texture()

            if x in range (265,285) and y in range(20,45):
                self.set_up10()
                self.phase=10
                self.figur=3
                self.update_current_preview_texture()

            if x in range (315,335) and y in range(20,45):
                self.set_up11()
                self.phase=11
                self.figur=4
                self.update_current_preview_texture()

            if x in range (365,385) and y in range(20,45):
                self.set_up12()
                self.phase=12
                self.figur=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range (300,700) and y in range(100,250):
                self.update_current_preview_texture()

        
        if self.phase == 9 and self.set_up9_active:
            if x in range (165,185) and y in range(20,45):
                self.set_up8()
                self.phase=8
                self.figur=1
                self.update_current_preview_texture()

            if x in range (215,235) and y in range(20,45):
                self.set_up9()
                self.phase=9
                self.figur=2
                self.update_current_preview_texture()

            if x in range (265,285) and y in range(20,45):
                self.set_up10()
                self.phase=10
                self.figur=3
                self.update_current_preview_texture()

            if x in range (315,335) and y in range(20,45):
                self.set_up11()
                self.phase=11
                self.figur=4
                self.update_current_preview_texture()

            if x in range (365,385) and y in range(20,45):
                self.set_up12()
                self.phase=12
                self.figur=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range (300,700) and y in range(100,250):
                self.update_current_preview_texture()
        
        
        if self.phase == 10 and self.set_up10_active:
            if x in range (165,185) and y in range(20,45):
                self.set_up8()
                self.phase=8
                self.figur=1
                self.update_current_preview_texture()

            if x in range (215,235) and y in range(20,45):
                self.set_up9()
                self.phase=9
                self.figur=2
                self.update_current_preview_texture()

            if x in range (265,285) and y in range(20,45):
                self.set_up10()
                self.phase=10
                self.figur=3
                self.update_current_preview_texture()

            if x in range (315,335) and y in range(20,45):
                self.set_up11()
                self.phase=11
                self.figur=4
                self.update_current_preview_texture()

            if x in range (365,385) and y in range(20,45):
                self.set_up12()
                self.phase=12
                self.figur=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range (300,700) and y in range(100,250):
                self.update_current_preview_texture()

       
        if self.phase == 11 and self.set_up11_active:
            if x in range (165,185) and y in range(20,45):
                self.set_up8()
                self.phase=8
                self.figur=1
                self.update_current_preview_texture()

            if x in range (215,235) and y in range(20,45):
                self.set_up9()
                self.phase=9
                self.figur=2
                self.update_current_preview_texture()

            if x in range (265,285) and y in range(20,45):
                self.set_up10()
                self.phase=10
                self.figur=3
                self.update_current_preview_texture()

            if x in range (315,335) and y in range(20,45):
                self.set_up11()
                self.phase=11
                self.figur=4
                self.update_current_preview_texture()

            if x in range (365,385) and y in range(20,45):
                self.set_up12()
                self.phase=12
                self.figur=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range (300,700) and y in range(100,250):
                self.update_current_preview_texture()
        
        
        if self.phase == 12 and self.set_up12_active:
            if x in range (165,185) and y in range(20,45):
                self.set_up8()
                self.phase=8
                self.figur=1
                self.update_current_preview_texture()

            if x in range (215,235) and y in range(20,45):
                self.set_up9()
                self.phase=9
                self.figur=2
                self.update_current_preview_texture()

            if x in range (265,285) and y in range(20,45):
                self.set_up10()
                self.phase=10
                self.figur=3
                self.update_current_preview_texture()

            if x in range (315,335) and y in range(20,45):
                self.set_up11()
                self.phase=11
                self.figur=4
                self.update_current_preview_texture()

            if x in range (365,385) and y in range(20,45):
                self.set_up12()
                self.phase=12
                self.figur=5
                self.update_current_preview_texture()

            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

            if x in range (300,700) and y in range(100,250):
                self.update_current_preview_texture()


    def on_update(self, delta_time):
        if self.phase==1:
            if self.Figur.center_x<=1001 and self.Figur.center_y<=1001 and self.Figur.center_x>=1 and self.Figur.center_y>=1:
                self.Figur_liste.update()
                self.physiks_engine.update()
                self.ausgang_liste.update()
                self.trank_liste.update()
                diamant_liste=arcade.check_for_collision_with_list(self.Figur,self.diamant_liste)
                trank_hitliste=arcade.check_for_collision_with_list(self.Figur,self.trank_liste)
                self.time += delta_time

                for self.diamant in diamant_liste:
                    self.diamant.kill()
                    self.punkte+=1

                    if self.punkte==9:
                       self.block_liste.remove(self.ausgang)
                       #self.ausgang.kill()

                for trank in trank_hitliste:
                    trank.kill()
                    self.geschwindigkeitp= self.geschwindigkeitp*2
                    self.geschwindigkeitm= self.geschwindigkeitm*2
         
    

    def on_draw(self):
        self.clear()

        if self.phase==0:
            arcade.draw_text("Start",500,800,arcade.color.GRAY,60,anchor_x="center",anchor_y="center",font_name="Kenney Future")
            arcade.draw_text("Anleitung",500,600,arcade.color.GRAY,60,anchor_x="center",anchor_y="center",font_name="Kenney Future")
            arcade.draw_text("Blöcke",500,400,arcade.color.GRAY,60,anchor_x="center",anchor_y="center",font_name="Kenney Future")
            arcade.draw_text("Figuren",500,200,arcade.color.GRAY,60,anchor_x="center",anchor_y="center",font_name="Kenney Future")

        if self.phase==1:
            self.block_liste.draw()
            self.diamant_liste.draw()
            self.trank_liste.draw()
            self.Figur_liste.draw()
            arcade.draw_text(9-self.punkte,975,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
            arcade.draw_text(round(self.time,1),49,975,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
            if self.Figur.center_x>=1001:
                self.sieg_liste.draw()
            if self.Figur.center_y>=1001:
                self.sieg_liste.draw()
            if self.Figur.center_x<=0:
                self.sieg_liste.draw()
            if self.Figur.center_y<=0:
                self.sieg_liste.draw()

        if self.phase==2:
            arcade.draw_text("Ziel:",150,850,arcade.color.GRAY,60,font_name="Kenney Future")
            arcade.draw_text("Sammle alle Diamanten",200,775,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("und gehe zum Ausgang",200,725,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("Tasten:",150,625,arcade.color.GRAY,60,font_name="Kenney Future")
            arcade.draw_text("W/UP:nach oben",200,550,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("S/DOWN:nach unten",200,500,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("D/RIGHT:nach rechts",200,450,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("A/LEFT:nach links",200,400,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("R:Neustart",200,350,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("Q:Spiel beenden",200,300,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("H:Zum Startbildschirm",200,250,arcade.color.GRAY,35,font_name="Kenney Future")
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==3:
            self.block_1.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",150,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",200,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",250,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",300,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",350,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==4:
            self.block_2.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",150,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",200,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",250,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",300,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",350,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==5:
            self.block_3.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",150,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",200,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",250,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",300,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",350,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==6:
            self.block_4.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",150,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",200,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",250,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",300,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",350,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==7:
            self.block_5.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",150,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",200,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",250,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",300,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",350,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==8:
            self.figur_1.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",175,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",225,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",275,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",325,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",375,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==9:
            self.figur_2.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",175,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",225,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",275,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",325,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",375,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==10:
            self.figur_3.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",175,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",225,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",275,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",325,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",375,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==11:
            self.figur_4.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",175,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",225,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",275,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",325,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",375,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")

        if self.phase==12:
            self.figur_5.draw()
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("1",175,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("2",225,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("3",275,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("4",325,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")
            arcade.draw_text("5",375,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center",font_name="Kenney Blocks")



window = Labyrinth()
arcade.run()