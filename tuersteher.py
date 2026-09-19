def tuersteher():
    alter = int(input("Wie alt bist du? "))
    if alter >= 18:
        print("Gehe schon rein")
    elif alter >= 14:
        print("Du bist zwar zu jung, aber ich kann  dir aber ein anderen zeigen. Sag einfach Ja oder nein. ")
        if alter == "Ja":
            print("Da um die Ecke ist ein Club für dich.")
        else:
            print("Okay, dann halt nicht")
    else:
        print("Du bist viel zu jung. Gehe lieber nach Hause.")

tuersteher()

