import arcade

class Labyrinth(arcade.Window):

    def __init__(self):
        
    
        super().__init__(1000,1000,"Labyrinth")
        self.phase=0
        self.set_up0()

    def set_up0(self):
        
        self.start_liste=arcade.SpriteList()
        self.figuren_liste=arcade.SpriteList()
        self.mauern_liste=arcade.SpriteList()
        self.anleitung_liste=arcade.SpriteList()
    
        start=arcade.Sprite("Komandos/K_Start.png")
        start.center_x=500
        start.center_y=800
        self.start_liste.append(start)

        figuren=arcade.Sprite("Komandos/K_Figuren.png")
        figuren.center_x=700
        figuren.center_y=300
        self.figuren_liste.append(figuren)

        mauern=arcade.Sprite("Komandos/K_Blöcke.png")
        mauern.center_x=300
        mauern.center_y=300
        self.mauern_liste.append(mauern)

        anleitung=arcade.Sprite("Komandos/K_Anleitung.png")
        anleitung.center_x=500
        anleitung.center_y=500
        self.anleitung_liste.append(anleitung)

    def set_up1(self):
    
        self.block_liste=arcade.SpriteList()
        self.diamant_liste=arcade.SpriteList()
        self.Killua_liste=arcade.SpriteList()
        self.ausgang_liste=arcade.SpriteList()
        self.trank_liste=arcade.SpriteList()
        self.sieg_liste=arcade.SpriteList()


        self.matrix = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                       [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2, 1, 1, 1],
                       [1, 0, 1, 0, 1, 0, 1, 1, 1, 2, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1],
                       [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1],
                       [1, 2, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1],
                       [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1],
                       [1, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
                       [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1],
                       [1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 2, 1],
                       [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1],
                       [1, 2, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
                       [1, 1, 0, 1, 2, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1],
                       [1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1],
                       [1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1],
                       [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 0, 0, 0, 0, 1],
                       [1, 3, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
                       [1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1],
                       [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1],
                       [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 2, 1],
                       [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]

        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if self.matrix[i][j] == 1:
                    block=arcade.Sprite("Blöcke/Block1.png")
                    block.center_x=(19-i)*50+25
                    block.center_y=(19-j)*50+25
                    self.block_liste.append(block)
                if self.matrix[i][j] == 2:
                    self.diamant=arcade.Sprite("diamant.png",0.09)
                    self.diamant.center_x=(19-i)*50+25
                    self.diamant.center_y=(19-j)*50+25
                    self.diamant_liste.append(self.diamant)
                if self.matrix[i][j] == 3:
                    trank=arcade.Sprite("Trank.png",0.08)
                    trank.center_x=(19-i)*50+25
                    trank.center_y=(19-j)*50+25
                    self.trank_liste.append(trank)
                
                    #i*50+25

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=[i]*50+25
        # block.center_y=[j]*50+25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=125
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=225
        # self.block_liste.append(block)
        
        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=525
        # self.block_liste.append(block)
        
        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=925
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=25
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=25
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=125
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=925
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=975
        # block.center_y=975
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=75
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=125
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=125
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=125
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=175
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=225
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=275
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=325
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=375
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=425
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=475
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=525
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=575
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=275
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=625
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=675
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=75
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=175
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=725
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=575
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=775
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=775
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=475
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=825
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=125
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=225
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=325
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=375
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=525
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=675
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=725
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=825
        # block.center_y=875
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=425
        # block.center_y=925
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=625
        # block.center_y=925
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=875
        # block.center_y=925
        # self.block_liste.append(block)

        # block=arcade.Sprite("Blöcke/Block1.png")
        # block.center_x=925
        # block.center_y=925
        # self.block_liste.append(block)

        self.Killua=arcade.Sprite("Figuren/Killua.png",0.04)
        self.Killua.center_x=75
        self.Killua.center_y=25
        self.Killua_liste.append(self.Killua)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=825
        # self.diamant.center_y=925
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=75
        # self.diamant.center_y=775
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=725
        # self.diamant.center_y=275
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=[i]*50+25
        # self.diamant.center_y=[j]*50+25
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=425
        # self.diamant.center_y=675
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=925
        # self.diamant.center_y=575
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=75
        # self.diamant.center_y=475
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=225
        # self.diamant.center_y=425
        # self.diamant_liste.append(self.diamant)

        # self.diamant=arcade.Sprite("diamant.png",0.09)
        # self.diamant.center_x=925
        # self.diamant.center_y=75
        # self.diamant_liste.append(self.diamant)

        # self.ausgang=arcade.Sprite("Blöcke/Block1.png")
        # self.ausgang.center_x=975
        # self.ausgang.center_y=775
        # self.ausgang_liste.append(self.ausgang)

        # trank=arcade.Sprite("Trank.png",0.08)
        # trank.center_x=[i]*50+25
        # trank.center_y=[j]*50+25
        # self.trank_liste.append(trank)

        self.sieg=arcade.Sprite("Sieg.png")
        self.sieg.center_x=500
        self.sieg.center_y=475
        self.sieg_liste.append(self.sieg)

        self.physiks_engine = arcade.PhysicsEngineSimple(self.Killua,self.block_liste)
        
        self.punkte=0
        self.time=0.0
        self.geschwindigkeitp=2
        self.geschwindigkeitm=-2

        self.hintergrundmusik1 = arcade.load_sound("bridge.wav")
        self.player=arcade.play_sound(self.hintergrundmusik1,looping=True)

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.UP:
            self.Killua.change_y = self.geschwindigkeitp
        if symbol == arcade.key.RIGHT:
            self.Killua.change_x = self.geschwindigkeitp
        if symbol == arcade.key.DOWN:
            self.Killua.change_y = self.geschwindigkeitm
        if symbol == arcade.key.LEFT:
            self.Killua.change_x = self.geschwindigkeitm

        if symbol == arcade.key.W:
            self.Killua.change_y = self.geschwindigkeitp
        if symbol == arcade.key.D:
            self.Killua.change_x = self.geschwindigkeitp
        if symbol == arcade.key.S:
            self.Killua.change_y = self.geschwindigkeitm
        if symbol == arcade.key.A:
            self.Killua.change_x = self.geschwindigkeitm

        if symbol == arcade.key.Q:
            arcade.close_window()
        if symbol == arcade.key.R:
            self.Killua.center_x=75
            self.Killua.center_y=25

            self.time=0.0
            self.punkte=0
            self.geschwindigkeitp=2
            self.geschwindigkeitm=-2

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=825
            self.diamant.center_y=925
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=75
            self.diamant.center_y=775
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=725
            self.diamant.center_y=275
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=475
            self.diamant.center_y=875
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=425
            self.diamant.center_y=675
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=925
            self.diamant.center_y=575
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=75
            self.diamant.center_y=475
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=225
            self.diamant.center_y=425
            self.diamant_liste.append(self.diamant)

            self.diamant=arcade.Sprite("diamant.png",0.09)
            self.diamant.center_x=925
            self.diamant.center_y=75
            self.diamant_liste.append(self.diamant)

            trank=arcade.Sprite("Trank.png",0.3)
            trank.center_x=75
            trank.center_y=225
            self.trank_liste.append(trank)

    def set_up2(self):
        self.anleitungseite_liste=arcade.SpriteList()
 
        anleitungseite=arcade.Sprite("Anleitung.png")
        anleitungseite.center_x=500
        anleitungseite.center_y=475
        self.anleitung_liste.append(anleitungseite)

    def set_up3(self):
        self.block_1=arcade.SpriteList()

        block1=arcade.Sprite("Blöcke/Block1.png",10)
        block1.center_x=500
        block1.center_y=600
        self.block_1.append(block1)

    def set_up4(self):
        self.block_2=arcade.SpriteList()

        block2=arcade.Sprite("Blöcke/Block2.png",10)
        block2.center_x=500
        block2.center_y=600
        self.block_2.append(block2)

    def set_up5(self):
        self.block_3=arcade.SpriteList()

        block3=arcade.Sprite("Blöcke/Block3.png",10)
        block3.center_x=500
        block3.center_y=600
        self.block_3.append(block3)

    def set_up6(self):
        self.block_4=arcade.SpriteList()

        block4=arcade.Sprite("Blöcke/Block4.png",10)
        block4.center_x=500
        block4.center_y=600
        self.block_4.append(block4)

    def set_up7(self):
        self.block_5=arcade.SpriteList()

        block5=arcade.Sprite("Blöcke/Block5.png",10)
        block5.center_x=500
        block5.center_y=600
        self.block_5.append(block5)

    def set_up8(self):
        self.figur_1=arcade.SpriteList()

        figur1=arcade.Sprite("Figuren/Killua.png",0.6)
        figur1.center_x=500
        figur1.center_y=600
        self.figur_1.append(figur1)

    def set_up9(self):
        self.figur_2=arcade.SpriteList() 

        figur2=arcade.Sprite("Figuren/link.png",0.3)
        figur2.center_x=500
        figur2.center_y=600
        self.figur_2.append(figur2)

    def set_up10(self):
        self.figur_3=arcade.SpriteList() 

        figur3=arcade.Sprite("Figuren/Gelb.png",1.2)
        figur3.center_x=500
        figur3.center_y=600
        self.figur_3.append(figur3)

    def set_up11(self):
        self.figur_4=arcade.SpriteList() 

        figur4=arcade.Sprite("Figuren/Fizzaroli.png",1.4)
        figur4.center_x=500
        figur4.center_y=600
        self.figur_4.append(figur4)
 
    def set_up12(self):
        self.figur_5=arcade.SpriteList() 

        figur5=arcade.Sprite("Figuren/Cloud.png",0.7)
        figur5.center_x=500
        figur5.center_y=600
        self.figur_5.append(figur5)
        
    def on_key_release(self, symbol, modifiers):
            if symbol == arcade.key.UP:
                self.Killua.change_y = 0
            if symbol == arcade.key.RIGHT:
                self.Killua.change_x = 0
            if symbol == arcade.key.DOWN:
                self.Killua.change_y = 0
            if symbol == arcade.key.LEFT:
                self.Killua.change_x = 0
    
            if symbol == arcade.key.W:
                self.Killua.change_y = 0
            if symbol == arcade.key.D:
                self.Killua.change_x = 0
            if symbol == arcade.key.S:
                self.Killua.change_y = 0
            if symbol == arcade.key.A:
                self.Killua.change_x = 0


    def on_update(self, delta_time):
        if self.phase==0:
           pass
        if self.phase==1:
            if self.Killua.center_x<=1001:
                self.Killua_liste.update()
                self.physiks_engine.update()
                self.ausgang_liste.update()
                self.trank_liste.update()
                diamant_liste=arcade.check_for_collision_with_list(self.Killua,self.diamant_liste)
                trank_hitliste=arcade.check_for_collision_with_list(self.Killua,self.trank_liste)
                self.time+= delta_time
                for self.diamant in diamant_liste:
                    self.diamant.kill()
                    self.hintergrundmusik3= arcade.load_sound("bonus.wav")
                    self.player=arcade.play_sound(self.hintergrundmusik3)
                    self.punkte+=1
                    if self.punkte==0:
                       self.ausgang.kill()
                for trank in trank_hitliste:
                    trank.kill()
                    #self.hintergrundmusik4 = arcade.load_sound("thunder.wav")
                    #self.player=arcade.play_sound(self.hintergrundmusik4)
                    self.geschwindigkeitp= self.geschwindigkeitp*2
                    self.geschwindigkeitm= self.geschwindigkeitm*2
            else: 
                arcade.stop_sound(self.player)
         
        if self.phase==2:
            pass
    
    def on_draw(self):
        self.clear()

        if self.phase==0:
            self.start_liste.draw()
            self.figuren_liste.draw()
            self.mauern_liste.draw()
            self.anleitung_liste.draw()
        if self.phase==1:
            self.block_liste.draw()
            self.diamant_liste.draw()
            self.trank_liste.draw()
            self.Killua_liste.draw()
            self.ausgang_liste.draw()
            arcade.draw_text(9-self.punkte,975,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
            arcade.draw_text(round(self.time,1),49,975,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
            if self.Killua.center_x>=1001:
                self.sieg_liste.draw()
        if self.phase==2:
            self.anleitung_liste.draw()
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



    def on_mouse_press(self, x, y, button, modifiers):
        if self.set_up0:
            if x in range(400,600) and y in range(770,825):
                self.set_up1()
                self.phase=1
            if x in range(340,630) and y in range(475,530):
                self.set_up2()
                self.phase=2
            if x in range(200,400) and y in range(280,335):
                self.set_up3()
                self.phase=3
            if x in range(600,800) and y in range(280,335):
                self.set_up8()
                self.phase=8
                
        if self.set_up2:
            if x in range(800,940) and y in range(0,100):
                self.set_up0()
                self.phase=0

        if self.set_up3:
            if x in range (140,160) and y in range(20,45):
                self.set_up3()
                self.phase=3
            if x in range (190,210) and y in range(20,45):
                self.set_up4()
                self.phase=4
            if x in range (240,260) and y in range(20,45):
                self.set_up5()
                self.phase=5
            if x in range (290,310) and y in range(20,45):
                self.set_up6()
                self.phase=6
            if x in range (340,360) and y in range(20,45):
                self.set_up7()
                self.phase=7

        if self.set_up8:
            if x in range (165,185) and y in range(20,45):
                self.set_up8()
                self.phase=8
            if x in range (215,235) and y in range(20,45):
                self.set_up9()
                self.phase=9
            if x in range (265,285) and y in range(20,45):
                self.set_up10()
                self.phase=10
            if x in range (315,335) and y in range(20,45):
                self.set_up11()
                self.phase=11
            if x in range (365,385) and y in range(20,45):
                self.set_up12()
                self.phase=12


Labyrinth()
arcade.run()