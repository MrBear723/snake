import tkinter
import random


def move_wrap(canvas, obj, move):
    canvas.move(obj, move[0], move[1])
    # Здесь нужно сделать так, чтобы ушедший "за экран" игрок
    # выходил с другой стороны
def do_nothing(x):
    return


def check_move():
    if canvas.coords(player) == canvas.coords(exit):
        label.config(text="Победа!")
        master.bind("<KeyPress>", do_nothing)
    for f in fires:
        if canvas.coords(player) == canvas.coords(f):
            label.config(text="Ты проиграл!")
            master.bind("<KeyPress>", do_nothing)


def prepare_and_start():
    global player, exit, fires, enemies
    canvas.delete("all")
    player_pos = (random.randint(1, N_X - 1) * step,
                  random.randint(1, N_Y - 1) * step)
    player = canvas.create_image(
        (player_pos[0], player_pos[1]), image=player_pic, anchor='nw')
    exit_pos = (random.randint(1, N_X - 1) * step,
                random.randint(1, N_Y - 1) * step)
    exit = canvas.create_image(
        (exit_pos[0], exit_pos[1]), image=exit_pic, anchor='nw')
    N_FIRES = 6  # Число клеток, заполненных огнем
    fires = []
    for i in range(N_FIRES):
        fire_pos = (random.randint(1, N_X - 1) * step,
                    random.randint(1, N_Y - 1) * step)
        fire = canvas.create_image(
            (fire_pos[0], fire_pos[1]), image=fire_pic, anchor='nw')
        fires.append(fire)
        N_ENEMIES = 4  # Число врагов
    enemies = []
    for i in range(N_ENEMIES):
        enemy_pos = (random.randint(1, N_X - 1) * step,
                     random.randint(1, N_Y - 1) * step)
        enemy = canvas.create_image(
            (enemy_pos[0], enemy_pos[1]), image=enemy_pic, anchor='nw')
        enemies.append((enemy,
                        random.choice([always_right, random_move])))
    label.config(text="Найди выход!")
    master.bind("<KeyPress>", key_pressed)


def key_pressed(event):
    if event.keysym == 'Up':
        move_wrap(canvas, player, (0, -step))
    # Здесь нужно дописать то, что нужно, чтобы все остальные
    # клавиши работали
    check_move()


master = tkinter.Tk()

ronaldo = tkinter.PhotoImage(file='../images/pixil-frame-0 (6).png')
step = 60
N_X = 10
N_Y = 10
canvas = tkinter.Canvas(
    master, bg='blue', height=step * N_X, width=step * N_Y)
restart = tkinter.Button(master, text="Начать заново",
                         command=prepare_and_start)
restart.pack()

player_pos = (random.randint(1, N_X - 1) * step,
              random.randint(1, N_Y - 1) * step)
exit_pos = (random.randint(1, N_X - 1) * step,
            random.randint(1, N_Y - 1) * step)

player = canvas.create_oval(
    (player_pos[0], player_pos[1]),
    (player_pos[0] + step, player_pos[1] + step),
    fill='green'
)
exit = canvas.create_oval(
    (exit_pos[0], exit_pos[1]),
    (exit_pos[0] + step, exit_pos[1] + step),
    fill='yellow'
)

label = tkinter.Label(master, text="Найди выход")
label.pack()
canvas.pack()
master.bind("<KeyPress>", key_pressed)
master.mainloop()
