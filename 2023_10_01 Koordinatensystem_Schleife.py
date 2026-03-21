import arcade
arcade.open_window(1000,1000, "Koordinatensystem")
arcade.set_background_color(arcade.color.BLACK)
arcade.start_render()

i=60
while i <= 540:
    if i== 300:
      arcade.draw_line(0,i,580,i,arcade.color.ELECTRIC_ULTRAMARINE,5)
      arcade.draw_line(i,0,i,580,arcade.color.ELECTRIC_ULTRAMARINE,5)
    else:
      arcade.draw_line(0,i,600,i,arcade.color.ELECTRIC_ULTRAMARINE)
      arcade.draw_line(i,0,i,600,arcade.color.ELECTRIC_ULTRAMARINE)
      arcade.draw_line(315,i,285,i,arcade.color.ELECTRIC_ULTRAMARINE,5)
      arcade.draw_line(i,315,i,285,arcade.color.ELECTRIC_ULTRAMARINE,5)
      arcade.draw_text(i//60-5,i,260,arcade.color.ELECTRIC_ULTRAMARINE,20,anchor_x="center")
      arcade.draw_text(i//60-5,260,i,arcade.color.ELECTRIC_ULTRAMARINE,20,anchor_y="center")

    print(i)
    i=i+60  

arcade.draw_line(285,285,315,315,arcade.color.ELECTRIC_ULTRAMARINE,5)

arcade.draw_triangle_filled(600,300, 580, 285,580,315,arcade.color.ELECTRIC_ULTRAMARINE)
arcade.draw_triangle_filled(300,600, 285, 580,315,580,arcade.color.ELECTRIC_ULTRAMARINE)

arcade.draw_text(0,270,270,arcade.color.ELECTRIC_ULTRAMARINE,20,anchor_x="center",anchor_y="center")

arcade.finish_render()
arcade.run()
