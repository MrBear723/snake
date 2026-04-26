import tkinter


def key_pressed(event):
    if event.keysym == 'Up':
        canvas.move(oval, 0, -10)
    elif event.keysym == 'Down':
        canvas.move(oval, 0, +10)
    elif event.keysym == 'Right':
        canvas.move(oval, 10, 0)
    elif event.keysym == 'Left':
        canvas.move(oval, -10, 0)
    else:
        canvas.coords(oval, (300, 300, 310, 310))

    coordinates = canvas.coords(oval)
    label.config(text=f'Coordinates: {coordinates}')

    if canvas.coords(oval)[1] < 0:
        canvas.move(oval, 0, height)
    if canvas.coords(oval)[1] > 600:
        canvas.move(oval, 0, -height)
    if canvas.coords(oval)[2] < 0:
        canvas.move(oval, width, 0)
    if canvas.coords(oval)[2] > 600:
        canvas.move(oval, -width, 0)
master = tkinter.Tk()
height, width = 600, 600
label = tkinter.Label(master, text="Coordinates: ")
label.pack()
canvas = tkinter.Canvas(master, bg='blue', height=600, width=600)
oval = canvas.create_oval((300, 300), (310, 310), fill='red')
canvas.pack()
master.bind("<KeyPress>", key_pressed)
master.mainloop()
