import turtle as t
import tkinter as tk
t.penup()
def rectangle(x, y,length,breadth):
    t.goto(x, y)
    t.pendown()
    for _ in range(2):
        t.forward(length)
        t.right(90)
        t.forward(breadth)
        t.right(90)
    t.penup()

rectangle(-50, -200, 100, 50)
t.write("Hello, World!", -190, 90)
t.mainloop()


  




