import turtle
t = turtle.Turtle()

x = 123


clr = 'red'
def left_shift_clip(x,s,nbits):
  y = x << s
  if y > (2**nbits - 1):
    y = 2**nbits - 1
  return y
def swap_bit(x, p1, p2):
  b1 = x & (1 << p1)
  b1_shift= b1 <<(p2 - p1)
  b2 = x & (1 << p2)
  b2_shift = b2 >> (p2 - p1)
  tmp = (1<<p1) | (1 << p2)
  tmp = 255^tmp
  x_new = x & tmp
  y= x_new | b1_shift | b2_shift
  return y
def reverse_bits(x):
 x=0
 for i in range(8):
    b = (x & (1 << i)) >> i
    x = x | (b << (7-i))
 return x
def draw_sq(x, y, clr):
  t.penup()
  t.goto(x, y)
  t.setheading(0)
  t.pendown()
  t.fillcolor(clr)
  t.begin_fill()
  for _ in range(4):
    t.forward(20)
    t.left(90)
  t.end_fill()
  t.penup()


#draw_sq(0, 0, 'red')
t.speed(0)
x = 234
import time

ts = turtle.Screen()
ts.tracer(0)

#pattern = int(input('A number between 0 and 255'))
t.penup()


style = 6

if style == 0:
  pattern = 0b000000011
if style == 1:
  pattern = 0b11000000
if style == 2:
  pattern = 0b11000011
if style == 3:
  pattern = 0b00000001
if style == 4:
    pattern = 0b00001001
if style == 5:
    pattern = 0b01010101
if style == 6:
    pattern = 0b00100011


for cnt in range(1000):
  if style == 0:
    pattern = pattern << 2
    if pattern > 0b11111111: 
      pattern = 0b00000011
  if style == 1:
    pattern = pattern >> 2
    if pattern == 0b00000000:
      pattern = 0b11000000
  if style == 2:
    pattern = pattern ^ 0b11111111
  if style == 3:
    if pattern == 0b11111111:
      pattern = 0b00000000
    pattern = pattern | (1 << cnt%8)
  if style == 4:
        if pattern == 0b10010000:
         pattern = 0b000001001
        pattern = left_shift_clip(pattern, 1, 8)
  if style == 5:
        if pattern == 0b11111111:
         pattern = 0b01010101
        pattern = swap_bit(pattern, 0, 3)
        pattern = swap_bit(pattern, 1, 4)
        pattern = swap_bit(pattern, 2, 5)
        pattern = swap_bit(pattern, 3, 6)
        pattern = swap_bit(pattern, 4, 7)
  if style == 6:
        if pattern == 0b11000100:
         pattern = 0b00100011
        pattern = reverse_bits(pattern)
    


  ts.tracer(0)
  for kk in range(8):
    b = (pattern & (2**kk)) >> kk
    t.goto(100 - 40*kk, 40)
    t.write('b' + str(kk))
    if b == 1:
      draw_sq(100- 40*kk, 0, 'red')
    else:
      draw_sq(100 - 40*kk, 0, 'white')
  ts.update()
  time.sleep(0.5)



