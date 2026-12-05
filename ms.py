import random
import tkinter as tk

window = tk.Tk()
window.title("Minesweeper")
window.geometry("700x700")

answer = int(
    input(
        "Enter number of mines (10-30)Please enter a number between 10 and 30(below ten - easy , above ten and below 20 medium\n and above twenty till thirty hard):: "
    )
)
while answer < 10 or answer > 30:
  answer = int(input("Invalid input.  "))
otheranswer = input(
    "What should the playing size of the board be? (9x9(easy),11x11(medium),15x15(hard)): "
)
Nrows = 11
Ncols = 11
if otheranswer == "15x15":
  Nrows = 15
  Ncols = 15
elif otheranswer == "9x9":
  Nrows = 9
  Ncols = 9

Nmines = answer
flags_remaining = Nmines
elapsed_seconds = 0
game_over = False
timer_id = None


def update_flag_label():
  flags_label.config(text=f"Flags: {flags_remaining}")


def stop_timer():
  global timer_id
  if timer_id is not None:
    window.after_cancel(timer_id)
    timer_id = None


def update_timer():
  global elapsed_seconds, timer_id
  if game_over:
    return
  elapsed_seconds += 1
  timer_label.config(text=f"Time: {elapsed_seconds}s")
  timer_id = window.after(1000, update_timer)


def find_neighbors(r0, c0):
  nn = []

  temp_c = [c0 - 1, c0, c0 + 1]
  temp_r = [r0 - 1, r0, r0 + 1]

  temp_c = [x for x in temp_c if x > -1 and x < Ncols]
  temp_r = [x for x in temp_r if x > -1 and x < Nrows]

  for r in temp_r:
    for c in temp_c:
      nn.append((r, c))

  nn.remove((r0, c0))
  return nn


colors = ["white","blue","green","red","dark blue","brown","cyan","black","gray",]


def clickOn(r, c):
  global game_over
  if game_over:
    return
  if buttons[r][c]["state"] == "F" or buttons[r][c]["state"] == "?":
    return

  if field[r][c] == 9:
    game_over = True
    stop_timer()
    for kk in range(0, Nrows):
      for jj in range(Ncols):
        buttons[kk][jj]["state"] = "disabled"
        buttons[kk][jj].config(relief=tk.SUNKEN)
        if field[kk][jj] == 9:
          buttons[kk][jj]["text"] = "*"
          buttons[kk][jj].config(
              background="red", disabledforeground="black"
          )

  elif field[r][c] != 0:
    buttons[r][c]["state"] = "disabled"
    buttons[r][c].config(relief=tk.SUNKEN)

    buttons[r][c]["text"] = str(field[r][c])
    buttons[r][c].config(disabledforeground=colors[field[r][c]])
  else:
    OpenUp(r, c)

  if checkWinner():
    game_over = True
    stop_timer()
    print("Player Won")
    for location in locations:
      loc_xy = divmod(location, Ncols)
      buttons[loc_xy[0]][loc_xy[1]]["state"] = "disabled"
      buttons[loc_xy[0]][loc_xy[1]].config(relief=tk.SUNKEN)
      buttons[loc_xy[0]][loc_xy[1]]["text"] = "*"
      buttons[loc_xy[0]][loc_xy[1]].config(
          background="green", disabledforeground="black"
      )


def checkWinner():
  count = 0
  for r in range(Nrows):
    for c in range(Ncols):
      if buttons[r][c]["state"] == "disabled":
        count = count + 1

  if count == Nrows * Ncols - Nmines:
    return True


def OpenUp(r, c):
  if buttons[r][c]["state"] == "disabled":
    return

  buttons[r][c]["state"] = "disabled"
  buttons[r][c].config(relief=tk.SUNKEN)

  if field[r][c] == 0:
    nn = find_neighbors(r, c)
    for neighbors in nn:
      OpenUp(neighbors[0], neighbors[1])
  else:
    buttons[r][c]["text"] = str(field[r][c])
    buttons[r][c].config(disabledforeground=colors[field[r][c]])


buttons = []


def right_click(event, r, c):
  global flags_remaining
  if game_over:
    return
  if buttons[r][c]["text"] == " ":
    buttons[r][c]["text"] = "F"
    buttons[r][c].config(disabledforeground="black")
    buttons[r][c]["state"] = "disabled"
    flags_remaining -= 1
    update_flag_label()
  elif buttons[r][c]["text"] == "F":
    buttons[r][c]["text"] = "?"
    buttons[r][c].config(disabledforeground="black")
    buttons[r][c]["state"] = "disabled"
    flags_remaining += 1
    update_flag_label()
  else:
    buttons[r][c]["text"] = " "
    buttons[r][c].config(disabledforeground="black")
    buttons[r][c]["state"] = "normal"


def create_board():
  for kk in range(Nrows):
    buttons.append([])
    for jj in range(Ncols):
      b = tk.Button(command=lambda r=kk, c=jj: clickOn(r, c))
      b.bind("<Button-3>", lambda event, r=kk, c=jj: right_click(event, r, c))
      b.grid(row=kk, column=jj)
      b["width"] = 2
      b["font"] = 40
      b["text"] = " "
      buttons[kk].append(b)


def place_mines():
  global locations
  locations_all = [x for x in range(Nrows * Ncols)]
  locations = random.sample(locations_all, Nmines)


locations = [53, 62, 28, 38, 52, 25, 39, 64, 2, 69]


field = [[0 for _ in range(Ncols)] for _ in range(Nrows)]


def update_field():
  for location in locations:
    loc_xy = divmod(location, Ncols)
    field[loc_xy[0]][loc_xy[1]] = 9

    nn = find_neighbors(loc_xy[0], loc_xy[1])

    for neighbors in nn:
      if field[neighbors[0]][neighbors[1]] != 9:
        field[neighbors[0]][neighbors[1]] += 1


create_board()
place_mines()
update_field()


info_frame = tk.Frame(window)
info_frame.grid(row=Nrows, column=0, columnspan=Ncols, pady=10)

flags_label = tk.Label(
    info_frame, text=f"Flags: {flags_remaining}", font=("Arial", 14)
)
flags_label.pack(side=tk.LEFT, padx=20)

timer_label = tk.Label(info_frame, text="Time: 0s", font=("Arial", 14))
timer_label.pack(side=tk.RIGHT, padx=20)


timer_id = window.after(1000, update_timer)

window.mainloop()



  

    


    