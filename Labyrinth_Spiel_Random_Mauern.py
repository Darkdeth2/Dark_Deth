import random
from pathlib import Path

import arcade

BASE_DIR = Path(__file__).resolve().parent


def asset_path(relative_path):
    path = BASE_DIR / relative_path
    if not path.is_file():
        raise FileNotFoundError(f"Asset nicht gefunden: {path}")
    return str(path)



class Labyrinth(arcade.Window):
    MAZE_SIZE = 20
    DIAMOND_COUNT = 9
    POTION_COUNT = 4
    EXTRA_PASSAGE_COUNT = 12
    COLLECTIBLE_MIN_DISTANCE = 5

    def __init__(self):
        super().__init__(1000,1000,"Labyrinth")
        self.phase=0
        self.set_up_Startseite()
        self.block=0
        self.figur=0



    def set_up_Startseite(self):
        self.phase = 0


    def _generate_maze(self):
        matrix = [[1] * self.MAZE_SIZE for _ in range(self.MAZE_SIZE)]
        start = (1, 1)
        matrix[start[0]][start[1]] = 0
        visited = {start}
        stack = [start]
        directions = ((0, 2), (0, -2), (2, 0), (-2, 0))
        passage_directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while stack:
            row, column = stack[-1]
            neighbors = [
                (row + row_step, column + column_step)
                for row_step, column_step in directions
                if (row + row_step, column + column_step) not in visited
                and 1 <= row + row_step < self.MAZE_SIZE - 1
                and 1 <= column + column_step < self.MAZE_SIZE - 1
            ]
            if not neighbors:
                stack.pop()
                continue

            next_row, next_column = random.choice(neighbors)
            matrix[(row + next_row) // 2][(column + next_column) // 2] = 0
            matrix[next_row][next_column] = 0
            visited.add((next_row, next_column))
            stack.append((next_row, next_column))

        # Add spaced connections to the inner right and bottom edges without
        # turning either edge into one long, empty corridor.
        for edge_positions in (
            [
                (self.MAZE_SIZE - 2, column, column)
                for column in range(1, self.MAZE_SIZE - 1)
                if matrix[self.MAZE_SIZE - 3][column] == 0
            ],
            [
                (row, self.MAZE_SIZE - 2, row)
                for row in range(1, self.MAZE_SIZE - 1)
                if matrix[row][self.MAZE_SIZE - 3] == 0
            ],
        ):
            random.shuffle(edge_positions)
            target_count = min(len(edge_positions), max(3, len(edge_positions) // 3))
            opened = []
            for row, column, edge_index in edge_positions:
                if all(
                    abs(edge_index - previous_index) > 1
                    for previous_index in opened
                ):
                    matrix[row][column] = 0
                    opened.append(edge_index)
                    if len(opened) == target_count:
                        break

        possible_passages = []
        for row in range(1, self.MAZE_SIZE - 2):
            for column in range(1, self.MAZE_SIZE - 2):
                if matrix[row][column] != 1:
                    continue
                vertical_passage = (
                    matrix[row - 1][column] == 0
                    and matrix[row + 1][column] == 0
                )
                horizontal_passage = (
                    matrix[row][column - 1] == 0
                    and matrix[row][column + 1] == 0
                )
                if vertical_passage or horizontal_passage:
                    possible_passages.append((row, column))

        for row, column in random.sample(
            possible_passages,
            min(self.EXTRA_PASSAGE_COUNT, len(possible_passages)),
        ):
            matrix[row][column] = 0

        floor_positions = [
            (row, column)
            for row in range(self.MAZE_SIZE)
            for column in range(self.MAZE_SIZE)
            if matrix[row][column] == 0
        ]

        branch_positions = [
            (row, column)
            for row, column in floor_positions
            if sum(
                matrix[row + row_step][column + column_step] == 0
                for row_step, column_step in passage_directions
            ) >= 3
        ]
        collectible_count = self.DIAMOND_COUNT + self.POTION_COUNT

        def select_spaced_positions(positions):
            for _ in range(100):
                candidates = positions.copy()
                random.shuffle(candidates)
                selected_positions = []

                while candidates and len(selected_positions) < collectible_count:
                    position = candidates.pop()
                    selected_positions.append(position)

                    distances = {position: 0}
                    queue = [position]
                    for current_row, current_column in queue:
                        distance = distances[(current_row, current_column)]
                        if distance >= self.COLLECTIBLE_MIN_DISTANCE:
                            continue
                        for row_step, column_step in passage_directions:
                            neighbor = (
                                current_row + row_step,
                                current_column + column_step,
                            )
                            if (
                                0 <= neighbor[0] < self.MAZE_SIZE
                                and 0 <= neighbor[1] < self.MAZE_SIZE
                                and matrix[neighbor[0]][neighbor[1]] == 0
                                and neighbor not in distances
                            ):
                                distances[neighbor] = distance + 1
                                queue.append(neighbor)

                    candidates = [
                        candidate
                        for candidate in candidates
                        if distances.get(candidate, self.COLLECTIBLE_MIN_DISTANCE)
                        >= self.COLLECTIBLE_MIN_DISTANCE
                    ]

                if len(selected_positions) == collectible_count:
                    return selected_positions
            return None

        collectible_positions = select_spaced_positions(branch_positions)
        if collectible_positions is None:
            collectible_positions = select_spaced_positions(floor_positions)
        if collectible_positions is None:
            raise RuntimeError("Es konnten nicht genug verteilte Sammelobjekte platziert werden.")

        available_positions = [
            position
            for position in floor_positions
            if position not in collectible_positions
        ]
        start_row, start_column = random.choice(available_positions)
        available_positions.remove((start_row, start_column))
        exit_row, exit_column = random.choice(available_positions)
        matrix[start_row][start_column] = 5
        matrix[exit_row][exit_column] = 4

        random.shuffle(collectible_positions)
        for row, column in collectible_positions[:self.DIAMOND_COUNT]:
            matrix[row][column] = 2
        for row, column in collectible_positions[self.DIAMOND_COUNT:]:
            matrix[row][column] = 3

        return matrix


    def set_up_Spiel(self):
        self.phase = 1
        self.block_liste=arcade.SpriteList()
        self.diamant_liste=arcade.SpriteList()
        self.Figur_liste=arcade.SpriteList()
        self.eingang_liste=arcade.SpriteList()
        self.trank_liste=arcade.SpriteList()
        self.sieg_liste=arcade.SpriteList()

        self.matrix = self._generate_maze()
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if self.matrix[i][j] == 1:
                        block=arcade.Sprite(asset_path("Blöcke/Block1.png"))
                        if self.block == 1:
                            block.texture = arcade.load_texture(asset_path("Blöcke/Block1.png"))
                        elif self.block == 2:
                            block.texture = arcade.load_texture(asset_path("Blöcke/Block2.png"))
                        elif self.block == 3:
                            block.texture = arcade.load_texture(asset_path("Blöcke/Block3.png"))
                        elif self.block == 4:
                            block.texture = arcade.load_texture(asset_path("Blöcke/Block4.png"))
                        elif self.block == 5:
                            block.texture = arcade.load_texture(asset_path("Blöcke/Block5.png"))
                        block.center_x = j*50+25
                        block.center_y = (19-i)*50+25
                        self.block_liste.append(block)


                if self.matrix[i][j] == 2:
                        self.diamant=arcade.Sprite(asset_path("diamant.png"),0.09)
                        self.diamant.center_x=j*50+25
                        self.diamant.center_y=(19-i)*50+25
                        self.diamant_liste.append(self.diamant)


                if self.matrix[i][j] == 3:
                        trank=arcade.Sprite(asset_path("Trank.png"),0.08)
                        trank.center_x=j*50+25
                        trank.center_y=(19-i)*50+25
                        self.trank_liste.append(trank)


                if self.matrix[i][j] == 4:
                        self.ausgang=arcade.Sprite(asset_path("Blöcke/Block1.png"))
                        self.ausgang.center_x=j*50+25
                        self.ausgang.center_y=(19-i)*50+25
                        self.block_liste.append(self.ausgang)


                if self.matrix[i][j] ==5:
                        fig_map_game = {
                            1: asset_path("Figuren/Killua.png"),
                            2: asset_path("Figuren/link.png"),
                            3: asset_path("Figuren/Gelb.png"),
                            4: asset_path("Figuren/Fizzaroli.png"),
                            5: asset_path("Figuren/Cloud.png"),
                        }
                        path = fig_map_game.get(getattr(self, "figur", 1), asset_path("Figuren/Killua.png"))
                        self.Figur = arcade.Sprite(path)
                        self.Figur.scale = 40 / self.Figur.texture.height
                        self.Figur.center_x = j*50+25
                        self.Figur.center_y = (19-i)*50+25
                        self.Figur_liste.append(self.Figur)

        self.sieg=arcade.Sprite(asset_path("Sieg.png"))
        self.sieg.center_x=500
        self.sieg.center_y=475
        self.sieg_liste.append(self.sieg)

        self.physiks_engine = arcade.PhysicsEngineSimple(self.Figur, self.block_liste)
        self.punkte=0
        self.diamanten_gesamt = len(self.diamant_liste)
        self.ausgang_frei=False
        self.sieg_aktiv=False
        self.game_time=0.0
        self.geschwindigkeitp=120
        self.geschwindigkeitm=-120
        self.pressed_keys = set()



    def set_up_Anleitung(self):
        self.phase = 2



    BLOCK_CONFIG = {
        1: (asset_path("Blöcke/Block1.png"), 10),
        2: (asset_path("Blöcke/Block2.png"), 10),
        3: (asset_path("Blöcke/Block3.png"), 10),
        4: (asset_path("Blöcke/Block4.png"), 10),
        5: (asset_path("Blöcke/Block5.png"), 10),
    }



    FIGURE_CONFIG = {
        1: (asset_path("Figuren/Killua.png"), 0.6),
        2: (asset_path("Figuren/link.png"), 0.35),
        3: (asset_path("Figuren/Gelb.png"), 1.2),
        4: (asset_path("Figuren/Fizzaroli.png"), 1.4),
        5: (asset_path("Figuren/Cloud.png"), 0.7),
    }



    def set_up_block(self, block_id):
        self.phase = 2 + block_id
        block_attr = f"block_{block_id}"
        setattr(self, block_attr, arcade.SpriteList())
        texture, scale = self.BLOCK_CONFIG[block_id]
        block = arcade.Sprite(texture, scale)
        block.center_x = 500
        block.center_y = 600
        getattr(self, block_attr).append(block)
        self.block = block_id



    def set_up_block1(self): self.set_up_block(1)
    def set_up_block2(self): self.set_up_block(2)
    def set_up_block3(self): self.set_up_block(3)
    def set_up_block4(self): self.set_up_block(4)
    def set_up_block5(self): self.set_up_block(5)



    def set_up_figur(self, figur_id):
        self.phase = 7 + figur_id
        figur_attr = f"figur_{figur_id}"
        setattr(self, figur_attr, arcade.SpriteList())
        texture, scale = self.FIGURE_CONFIG[figur_id]
        figur = arcade.Sprite(texture, scale)
        figur.center_x = 500
        figur.center_y = 600
        getattr(self, figur_attr).append(figur)
        self.figur = figur_id



    def set_up_figur1(self): self.set_up_figur(1)
    def set_up_figur2(self): self.set_up_figur(2)
    def set_up_figur3(self): self.set_up_figur(3)
    def set_up_figur4(self): self.set_up_figur(4)
    def set_up_figur5(self): self.set_up_figur(5)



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
            tex = arcade.load_texture(asset_path(texture_path))
        except Exception as e:
            print(f"could not load texture {texture_path}: {e}")
            return
        preview.texture = tex
        print(f"preview sprite updated to {texture_path}")



    def on_key_press(self, symbol, modifiers):
        if self.phase == 1:
            if self._movement_key(symbol) is not None:
                self.pressed_keys.add(symbol)
                self._update_movement()

        if symbol == arcade.key.Q:
            arcade.close_window()

        if symbol == arcade.key.H:
            self.set_up_Startseite()
            self.phase = 0

        if symbol == arcade.key.R:
            self.set_up_Spiel()



    def _movement_key(self, symbol):
        return {
            arcade.key.UP: (0, self.geschwindigkeitp),
            arcade.key.W: (0, self.geschwindigkeitp),
            arcade.key.DOWN: (0, self.geschwindigkeitm),
            arcade.key.S: (0, self.geschwindigkeitm),
            arcade.key.RIGHT: (self.geschwindigkeitp, 0),
            arcade.key.D: (self.geschwindigkeitp, 0),
            arcade.key.LEFT: (self.geschwindigkeitm, 0),
            arcade.key.A: (self.geschwindigkeitm, 0),
        }.get(symbol, None)





    def _update_movement(self, delta_time=0):
        horizontal = 0
        vertical = 0

        if arcade.key.RIGHT in self.pressed_keys or arcade.key.D in self.pressed_keys:
            horizontal += self.geschwindigkeitp
        if arcade.key.LEFT in self.pressed_keys or arcade.key.A in self.pressed_keys:
            horizontal += self.geschwindigkeitm
        if arcade.key.UP in self.pressed_keys or arcade.key.W in self.pressed_keys:
            vertical += self.geschwindigkeitp
        if arcade.key.DOWN in self.pressed_keys or arcade.key.S in self.pressed_keys:
            vertical += self.geschwindigkeitm

        self.Figur.change_x = horizontal * delta_time
        self.Figur.change_y = vertical * delta_time


    def on_key_release(self, symbol, modifiers):
        if self.phase != 1:
            return
        if self._movement_key(symbol) is not None:
            self.pressed_keys.discard(symbol)
            self._update_movement()


    def on_deactivate(self):
        self.pressed_keys.clear()
        if hasattr(self, "Figur"):
            self.Figur.change_x = 0
            self.Figur.change_y = 0



    def on_mouse_press(self, x, y, button, modifiers):
        if self.phase == 0:
            if x in range(325,660) and y in range(755,820):
                self.set_up_Spiel()
                self.phase=1

            if x in range(220,775) and y in range(560,620):
                self.set_up_Anleitung()
                self.phase=2

            if x in range(300,690) and y in range(360,440):
                self.set_up_block1()
                self.phase=3

            if x in range(285,705) and y in range(160,225):
                self.set_up_figur1()
                self.phase=8
                        
        if self.phase ==2:
            if x in range(865,910) and y in range(0,100):
                self.set_up_Startseite()
                self.phase=0

        if self.phase in range(3, 8):
            block_buttons = [
                (140, 160, 20, 45, 1),
                (190, 210, 20, 45, 2),
                (240, 260, 20, 45, 3),
                (290, 310, 20, 45, 4),
                (340, 360, 20, 45, 5),
            ]
            selected_block = None
            for left, right, bottom, top, block_id in block_buttons:
                if self.click_in_rect(x, y, left, right, bottom, top):
                    selected_block = block_id
                    break

            if selected_block is not None:
                self.set_up_block(selected_block)
                self.update_current_preview_texture()
            elif self.click_in_rect(x, y, 800, 940, 0, 100):
                self.set_up_Startseite()
                self.phase = 0
            elif self.click_in_rect(x, y, 300, 700, 100, 250):
                self.update_current_preview_texture()

        if self.phase in range(8, 13):
            figure_buttons = [
                (165, 185, 20, 45, 1),
                (215, 235, 20, 45, 2),
                (265, 285, 20, 45, 3),
                (315, 335, 20, 45, 4),
                (365, 385, 20, 45, 5),
            ]
            selected_figure = None
            for left, right, bottom, top, figure_id in figure_buttons:
                if self.click_in_rect(x, y, left, right, bottom, top):
                    selected_figure = figure_id
                    break

            if selected_figure is not None:
                self.set_up_figur(selected_figure)
                self.update_current_preview_texture()
            elif self.click_in_rect(x, y, 800, 940, 0, 100):
                self.set_up_Startseite()
                self.phase = 0
            elif self.click_in_rect(x, y, 300, 700, 100, 250):
                self.update_current_preview_texture()



    def on_update(self, delta_time):
        if self.phase==1:
            if self.Figur.center_x<=1001 and self.Figur.center_y<=1001 and self.Figur.center_x>=1 and self.Figur.center_y>=1:
                self.Figur_liste.update()
                self._update_movement(delta_time)
                self.physiks_engine.update()
                self.trank_liste.update()
                diamant_liste=arcade.check_for_collision_with_list(self.Figur,self.diamant_liste)
                trank_hitliste=arcade.check_for_collision_with_list(self.Figur,self.trank_liste)
                self.game_time += delta_time

                for self.diamant in diamant_liste:
                    self.diamant.kill()
                    self.punkte+=1

                if not self.ausgang_frei and self.punkte >= self.diamanten_gesamt:
                    self.block_liste.remove(self.ausgang)
                    self.ausgang_frei = True

                if self.ausgang_frei and arcade.check_for_collision(self.Figur, self.ausgang):
                    self.sieg_aktiv = True

                for trank in trank_hitliste:
                    trank.kill()
                    self.geschwindigkeitp= self.geschwindigkeitp*2
                    self.geschwindigkeitm= self.geschwindigkeitm*2



    def click_in_rect(self, x, y, left, right, bottom, top):
        return left <= x < right and bottom <= y < top
    


    def _draw_block_buttons(self, x_positions):
        """Zeichne Blockauswahl-Buttons an den gegebenen x-Positionen."""
        arcade.draw_text("raus", 900, 35, arcade.color.GRAY, 20, anchor_x="center", anchor_y="center")
        for i, x in enumerate(x_positions, 1):
            arcade.draw_text(str(i), x, 35, arcade.color.GRAY, 20, anchor_x="center", anchor_y="center")
         


    def _draw_figure_buttons(self, x_positions):
        """Zeichne Figurauswahl-Buttons an den gegebenen x-Positionen."""
        arcade.draw_text("raus", 900, 35, arcade.color.GRAY, 20, anchor_x="center", anchor_y="center")
        for i, x in enumerate(x_positions, 1):
            arcade.draw_text(str(i), x, 35, arcade.color.GRAY, 20, anchor_x="center", anchor_y="center")



    def on_draw(self):
        self.clear()

        if self.phase==0:
            arcade.draw_text("Start",500,800,arcade.color.GRAY,60,anchor_x="center",anchor_y="center")
            arcade.draw_text("Anleitung",500,600,arcade.color.GRAY,60,anchor_x="center",anchor_y="center")
            arcade.draw_text("Blöcke",500,400,arcade.color.GRAY,60,anchor_x="center",anchor_y="center")
            arcade.draw_text("Figuren",500,200,arcade.color.GRAY,60,anchor_x="center",anchor_y="center")

        if self.phase==1:
            self.block_liste.draw()
            self.diamant_liste.draw()
            self.trank_liste.draw()
            self.Figur_liste.draw()
            arcade.draw_text(self.diamanten_gesamt-self.punkte,975,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
            arcade.draw_text(round(self.game_time,1),49,975,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")
            if self.sieg_aktiv:
                self.sieg_liste.draw()

        if self.phase==2:
            arcade.draw_text("Ziel:",150,850,arcade.color.GRAY,60)
            arcade.draw_text("Sammle alle Diamanten",200,775,arcade.color.GRAY,35)
            arcade.draw_text("und gehe zum Ausgang",200,725,arcade.color.GRAY,35)
            arcade.draw_text("Tasten:",150,625,arcade.color.GRAY,60)
            arcade.draw_text("W/UP:nach oben",200,550,arcade.color.GRAY,35)
            arcade.draw_text("S/DOWN:nach unten",200,500,arcade.color.GRAY,35)
            arcade.draw_text("D/RIGHT:nach rechts",200,450,arcade.color.GRAY,35)
            arcade.draw_text("A/LEFT:nach links",200,400,arcade.color.GRAY,35)
            arcade.draw_text("R:Neustart",200,350,arcade.color.GRAY,35)
            arcade.draw_text("Q:Spiel beenden",200,300,arcade.color.GRAY,35)
            arcade.draw_text("H:Zum Startbildschirm",200,250,arcade.color.GRAY,35)
            arcade.draw_text("raus",900,35,arcade.color.GRAY,20,anchor_x="center",anchor_y="center")

        if self.phase==3:
            self.block_1.draw()
            self._draw_block_buttons([150, 200, 250, 300, 350])

        if self.phase==4:
            self.block_2.draw()
            self._draw_block_buttons([150, 200, 250, 300, 350])

        if self.phase==5:
            self.block_3.draw()
            self._draw_block_buttons([150, 200, 250, 300, 350])

        if self.phase==6:
            self.block_4.draw()
            self._draw_block_buttons([150, 200, 250, 300, 350])

        if self.phase==7:
            self.block_5.draw()
            self._draw_block_buttons([150, 200, 250, 300, 350])

        if self.phase==8:
            self.figur_1.draw()
            self._draw_figure_buttons([175, 225, 275, 325, 375])

        if self.phase==9:
            self.figur_2.draw()
            self._draw_figure_buttons([175, 225, 275, 325, 375])

        if self.phase==10:
            self.figur_3.draw()
            self._draw_figure_buttons([175, 225, 275, 325, 375])

        if self.phase==11:
            self.figur_4.draw()
            self._draw_figure_buttons([175, 225, 275, 325, 375])

        if self.phase==12:
            self.figur_5.draw()
            self._draw_figure_buttons([175, 225, 275, 325, 375])



def main():
    Labyrinth()
    arcade.run()


if __name__ == "__main__":
    main()