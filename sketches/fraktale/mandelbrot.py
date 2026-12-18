left   = -2.25
right  = 0.75
bottom = -1.5
top    = 1.5

maxlimit = 2.0
maxiter = 20
x_step = 0.003
y_step = 0.003

colormode(RGB, range = 255)

def mandelbrot(cr, ci):
    c = complex(cr, ci)
    z = complex(0.0, 0.0)
    for i in range(maxiter):
        z = z*z + c
        if abs(z) > maxlimit:
            return i
    return maxiter

size(600, 600)
for x in range(WIDTH):
    cr = left + x*(right - left)/WIDTH
    for y in range(HEIGHT):
        ci = bottom + y*(top - bottom)/HEIGHT
        it_count = mandelbrot(cr, ci)
        if it_count == maxiter:
            fill(0, 0, 0)
            rect(x, y, 1, 1)
        else:
            fill((30*it_count)%256, (4*it_count)%256, (255 - (30*it_count))%256)
            rect(x, y, 1, 1)
        x += x_step
    y += y_step

print("I did it, Babe!")