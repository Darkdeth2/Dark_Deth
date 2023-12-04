import arcade

class Labyrinth(arcade.Window):
    def __init__(self):
        super().__init__(1000,1000,"Labyrinth")
        
        self.block_liste=arcade.SpriteList()
        self.link_liste=arcade.SpriteList()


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
        block.center_y=775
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

        link=arcade.Sprite("link.png")
        link.center_x=75
        link.center_y=25
        self.link_liste.append(link)



    def on_draw(self):
        self.clear()

        self.block_liste.draw()
        self.link_liste.draw()



Labyrinth()
arcade.run()