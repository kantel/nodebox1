from random import randint
colormode(RGB, range=255)

WIDTH, HEIGHT = 640, 400
malewitsch0 = ["#334775", "#6484ac", "#f09108", "#f2cf90",
               "#ea4e4a", "#e8434c", "#906120"]
malewitsch1 = ["#33477566", "#6484ac66", "#f0910866", "#f2cf9066",
               "#ea4e4a66", "#e8434c66", "#90612066"]

size(WIDTH, HEIGHT)
background("#62c777")
strokewidth(2)
for _ in range(200):
    x = randint(50, WIDTH - 50)
    y = randint(50, HEIGHT - 50)
    stroke(0, 150)
    fill(color(malewitsch0[(randint(0, len(malewitsch0) -1))]))
    circle(x, y, 5)
    nostroke()
    fill(color(malewitsch1[(randint(0, len(malewitsch1) -1))]))
    radius = randint(7, 40)
    circle(x, y, radius)

print("I did it, Babe!")