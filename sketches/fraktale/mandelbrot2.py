WIDTH, HEIGHT = 640, 480
colormode(RGB, range = 255)

max_iter = 50
R = 2
x_min, x_max = -2.1, 1
x_step = 0.003
y_min, y_max = -1.5, 1.5
y_step = 0.003

def get_iteration_color(it):
    color = makeColor( (30*it)%256, (4*it)%256, (255 - (30*it))%256 )
    return color

def mandelbrot(c):
    z = 0
    for it in range(max_iter):
        z = z*z + c
        if abs(z) > R:   # diverging
            return it
    return max_iter

size (WIDTH, HEIGHT)
# Hintergrundfarbe
background(0, 0, 0)

y = y_min
while y <= y_max:
    x = x_min
    while x <= x_max:
        c = x + y*1j
        it_count = mandelbrot(c)
        if it_count == max_iter:   # inside Mandelbrot set
            setColor(0, 0, 0)      # black
        else:                      # outside Mandelbrot set
            setColor(gdef get_iteration_color(it):
    color = makeColor( (30*it)%256, (4*it)%256, (255 - (30*it))%256 )
    return color)
        point(c)
        x += x_step
    y += y_step

print("I did it, Babe!")