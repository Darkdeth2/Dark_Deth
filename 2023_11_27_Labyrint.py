import arcade

class Labyrinth(arcade.Window):
    def __init__(self):
        super().__init__(1000,1000,"Labyrinth")
        
        self.block_liste=arcade.SpriteList()
        self.diamant_liste=arcade.SpriteList()
        self.link_liste=arcade.SpriteList()
        self.ausgang_liste=arcade.SpriteList()
        self.trank_liste=arcade.SpriteList()

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=125
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=925
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=25
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=25
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=125
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=925
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=975
        block.center_y=975
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=75
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=125
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=125
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=125
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=175
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=225
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=275
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=325
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=375
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=425
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=475
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=525
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=575
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=275
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=625
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=675
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=75
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=175
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=725
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=575
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=775
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=775
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=475
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=825
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=125
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=225
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=325
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=375
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=525
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=675
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=725
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=825
        block.center_y=875
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=425
        block.center_y=925
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=625
        block.center_y=925
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=875
        block.center_y=925
        self.block_liste.append(block)

        block=arcade.Sprite("Block.png")
        block.center_x=925
        block.center_y=925
        self.block_liste.append(block)

        self.link=arcade.Sprite("link.png")
        self.link.center_x=75
        self.link.center_y=25
        self.link_liste.append(self.link)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=825
        self.diamant.center_y=925
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=75
        self.diamant.center_y=775
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=725
        self.diamant.center_y=275
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=475
        self.diamant.center_y=875
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=425
        self.diamant.center_y=675
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=925
        self.diamant.center_y=575
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=75
        self.diamant.center_y=475
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=225
        self.diamant.center_y=425
        self.diamant_liste.append(self.diamant)

        self.diamant=arcade.Sprite("diamant.png")
        self.diamant.center_x=925
        self.diamant.center_y=75
        self.diamant_liste.append(self.diamant)

        self.ausgang=arcade.Sprite("block.png")
        self.ausgang.center_x=975
        self.ausgang.center_y=775
        self.ausgang_liste.append(self.ausgang)

        self.trank=arcade.Sprite("Trank.png")
        self.trank.center_x=625
        self.trank.center_y=625
        self.ausgang_liste.append(self.trank)

        self.physiks_engine = arcade.PhysicsEngineSimple(self.link,self.block_liste)
        
        self.punkte=0
        self.time=0.0
        

                  
    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.UP:
            self.link.change_y = 2
        if symbol == arcade.key.RIGHT:
            self.link.change_x = 2
        if symbol == arcade.key.DOWN:
            self.link.change_y = -2
        if symbol == arcade.key.LEFT:
            self.link.change_x = -2

        if symbol == arcade.key.W:
            self.link.change_y = 2
        if symbol == arcade.key.D:
            self.link.change_x = 2
        if symbol == arcade.key.S:
            self.link.change_y = -2
        if symbol == arcade.key.A:
            self.link.change_x = -2

    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.UP:
            self.link.change_y = 0
        if symbol == arcade.key.RIGHT:
            self.link.change_x = 0
        if symbol == arcade.key.DOWN:
            self.link.change_y = 0
        if symbol == arcade.key.LEFT:
            self.link.change_x = 0

        if symbol == arcade.key.W:
            self.link.change_y = 0
        if symbol == arcade.key.D:
            self.link.change_x = 0
        if symbol == arcade.key.S:
            self.link.change_y = 0
        if symbol == arcade.key.A:
            self.link.change_x = 0

    def on_update(self, delta_time):
       if self.link.center_x<=1001:
        self.link_liste.update()
        self.physiks_engine.update()
        self.ausgang_liste.update()
        self.trank_liste.update()
        diamant_liste =arcade.check_for_collision_with_list(self.link,self.diamant_liste)
        self.trank=arcade.check_for_collision_with_list(self.link,self.trank_liste)
        self.time=self.time + delta_time
        for self.diamant in diamant_liste:
           self.diamant.kill()
           self.punkte= self.punkte + 1
        if self.punkte==9:
            self.ausgang.kill()
        for self.trank in self.trank_liste:
            self.trank.kill()


    def on_draw(self):
        self.clear()

        self.block_liste.draw()
        self.diamant_liste.draw()
        self.trank_liste.draw()
        self.link_liste.draw()
        self.ausgang_liste.draw()
        arcade.draw_text(9-self.punkte,975,35,arcade.color.BLACK,20,anchor_x="center",anchor_y="center")
        arcade.draw_text(self.time,145,975,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
        if self.link.center_x>=1001:
           arcade.draw_text("You Win",500,500,arcade.color.ELECTRIC_CYAN,100,anchor_x="center",anchor_y="center")

Labyrinth()
arcade.run()