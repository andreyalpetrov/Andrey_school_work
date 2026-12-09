from turtle import *
tracer(0)

screensize(1000, 1000)
r = 30
lt(90)

for i in range(7):
    fd(10*r); rt(120)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*r, y*r)
        dot(3, 'red')


update()

done()
# ===============================

from turtle import *
tracer(0)
screensize(2000, 2000)
lt(90)

r = 30

for _ in range(4):
    fd(19*r); rt(90); fd(30*r); rt(90)

up()
fd(2*r); rt(90); fd(8*r); lt(90)
down()
for _ in range(4):
    fd(93*r); rt(90); fd(97*r); rt(90)


up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*r, y*r)
        dot(3, 'red')

update()
mainloop()