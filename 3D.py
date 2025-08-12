#pylint: disable=all
import turtle
import math
import os

current_dir = os.path.dirname(os.path.abspath(__file__))

def setup_screen():
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.setworldcoordinates(-300, -300, 300, 300)
    screen.title("Vẽ Hình 3D với Phép Chiếu Cavalier")
    return screen

def setup_pen():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    return pen

# VẼ TRỤC OXYZ 
def draw_axes(pen):
    pen.color("black")
    pen.goto(0, 0)
    pen.pendown()
    pen.goto(0, 270)
    pen.penup()
    pen.goto(0, 270)
    pen.write("y", font=("Arial", 12, "normal"))

    pen.color("black")
    pen.goto(0, 0)
    pen.pendown()
    pen.goto(270, 0)
    pen.penup()
    pen.goto(270, 0)
    pen.write("x", font=("Arial", 12, "normal"))

    pen.color("black")
    z_proj = cavalier_projection(270, 0, 0)
    pen.goto(cavalier_projection(0, 0, 0))
    pen.pendown()
    pen.goto(z_proj)
    pen.penup()
    pen.goto(z_proj)
    pen.write("z", font=("Arial", 12, "normal"))

    pen.goto(-5, -15)
    pen.write("O", font=("Arial", 12, "normal"))

# VẼ LƯỚI PIXEL
def draw_grid(pen):
    pen.color("lightgray")
    for x in range(-300, 301, 10):
        pen.penup()
        pen.goto(x, -300)
        pen.pendown()
        pen.goto(x, 300)
    for y in range(-300, 301, 10):
        pen.penup()
        pen.goto(-300, y)
        pen.pendown()
        pen.goto(300, y)
    pen.penup()


# PHÉP CHIẾU CAVALIER 
def cavalier_projection(x, y, z):
    angle_z = math.radians(225)
    depth = 1
    x2d = y + x * math.cos(angle_z) * depth 
    y2d = z + x * math.sin(angle_z) * depth
    return x2d, y2d

# PUT PIXEL 
def putpixel(pen, x, y, color="red"):
    pen.goto(int(round(x)), int(round(y)))
    pen.dot(4, color) 

# VẼ ĐOẠN THẲNG
def draw_line(pen, x1, y1, x2, y2, color="red"):
    x1, y1 = int(round(x1)), int(round(y1))
    x2, y2 = int(round(x2)), int(round(y2))

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    x, y = x1, y1

    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    if dx > dy:
        err = dx / 2
        while x != x2:
            putpixel(pen, x, y, color)
            x += sx
            err -= dy
            if err < 0:
                y += sy
                err += dx
    else:
        err = dy / 2
        while y != y2:
            putpixel(pen, x, y, color)
            y += sy
            err -= dx
            if err < 0:
                x += sx
                err += dy
    putpixel(pen, x, y, color)  # điểm cuối


# VẼ HỘP CHỮ NHẬT 

def draw_box(pen, origin, width, height, depth, color="red"):
    x0, y0, z0 = origin
    coords = [(x0 + dx, y0 + dy, z0 + dz)
              for dx in [0, width]
              for dy in [0, height]
              for dz in [0, depth]]
    points = [cavalier_projection(x, y, z) for (x, y, z) in coords]

    edges = [
        (0, 1), (0, 2), (0, 4), (1, 3), (1, 5),
        (2, 3), (2, 6), (3, 7), (4, 5), (4, 6),
        (5, 7), (6, 7),
    ]
    for start, end in edges:
        # Lấy tọa độ 3D của hai điểm
        x1, y1, z1 = coords[start]
        x2, y2, z2 = coords[end]
        # Xác định 3 cạnh phía sau tương ứng với 3 trục
        is_dotted = ((start == 0 and end == 1) or  # Cạnh song song trục x: (4, 5)
                     (start == 0 and end == 2) or  # Cạnh song song trục y: (4, 6)
                     (start == 0 and end == 4))     # Cạnh song song trục z: (0, 4)
        if is_dotted:
            x_start, y_start = points[start]
            x_end, y_end = points[end]
            dx = (x_end - x_start) / 50  # Chia thành 50 đoạn
            dy = (y_end - y_start) / 50
            count = 0
            for i in range(51):  # Vẽ 51 điểm để bao gồm cả điểm cuối
                if count % 6 < 2:  # Khoảng cách nét đứt
                    x = x_start + dx * i
                    y = y_start + dy * i
                    putpixel(pen, int(x), int(y), color)
                count += 1
        else:
            draw_line(pen, *points[start], *points[end], color)


# VẼ HÌNH LẬP PHƯƠNG 
def draw_cube(pen, origin, size, color="blue"):
    draw_box(pen, origin, size, size, size, color)


## VẼ HÌNH ELIP
def draw_ellipse_midpoint(pen, xc, yc, rx, ry, color="black", dotted=False):
    x = 0
    y = ry
    rx2 = rx * rx
    ry2 = ry * ry
    p1 = ry2 - rx2 * ry + 0.25 * rx2
    dx = 2 * ry2 * x
    dy = 2 * rx2 * y
    count = 0  # để điều khiển nét đứt

    pen.color(color)
    while dx < dy:
        for px, py in [(x, y), (-x, y), (x, -y), (-x, -y)]:
            is_dotted = dotted and (yc + py > yc)  # Áp dụng nét đứt cho y > yc
            if not is_dotted or count % 6 < 2:  # Giữ khoảng cách nét đứt
                putpixel(pen, xc + px, yc + py, color)
        x += 1
        dx = 2 * ry2 * x
        if p1 < 0:
            p1 += dx + ry2
        else:
            y -= 1
            dy = 2 * rx2 * y
            p1 += dx - dy + ry2
        count += 1

    p2 = ry2 * (x + 0.5)**2 + rx2 * (y - 1)**2 - rx2 * ry2
    while y >= 0:
        for px, py in [(x, y), (-x, y), (x, -y), (-x, -y)]:
            is_dotted = dotted and (yc + py > yc)  # Áp dụng nét đứt cho y > yc
            if not is_dotted or count % 6 < 2:
                putpixel(pen, xc + px, yc + py, color)
        y -= 1
        dy = 2 * rx2 * y
        if p2 > 0:
            p2 += rx2 - dy
        else:
            x += 1
            dx = 2 * ry2 * x
            p2 += dx - dy + rx2
        count += 1

# VẼ HÌNH CẦU
def draw_circle_midpoint(pen, xc, yc, r):
    x = 0
    y = r
    p = 1 - r
    while x <= y:
        for px, py in [
            (x, y), (-x, y), (x, -y), (-x, -y),
            (y, x), (-y, x), (y, -x), (-y, -x)
        ]:
            putpixel(pen, xc + px, yc + py)
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
            
def draw_sphere(pen, center, r):
    x, y, z = center
    xc, yc = cavalier_projection(x, y, z)
    draw_circle_midpoint(pen, xc, yc, r)
    draw_ellipse_midpoint(pen, xc, yc, r, int(r * 0.4), color="red", dotted=True)


# VẼ HÌNH TRỤ
def draw_cylinder(pen, center, radius, height, color="purple"):
    cx, cy, cz = center

    # Vẽ elip đáy dưới và trên
    bottom_center = cavalier_projection(cx, cy, cz)
    top_center = cavalier_projection(cx, cy, cz + height)

    ry = int(radius * 0.5)

    draw_ellipse_midpoint(pen, *bottom_center, radius, ry, color, dotted=True)  # Đáy dưới nét liền
    draw_ellipse_midpoint(pen, *top_center, radius, ry, color, dotted=False)  # Đỉnh trên nét đứt

    # Vẽ 2 đường sinh theo trục Y mới (hướng chiều sâu)
    for dy in [-radius, radius]:
        x = cx
        y = cy + dy
        bottom = (x, y, cz)
        top = (x, y, cz + height)

        x1, y1 = cavalier_projection(*bottom)
        x2, y2 = cavalier_projection(*top)

        draw_line(pen, x1, y1, x2, y2, color)

# NÚT BUTTON 
buttons = [
    {"label": "Hình hộp", "func": "box", "x": -280, "y": 280},
    {"label": "Hình cầu", "func": "sphere", "x": -280, "y": 250},
    {"label": "Hình lập phương", "func": "cube", "x": -280, "y": 220},
    {"label": "Hình trụ", "func": "cylinder", "x": -280, "y": 190}
]

BUTTON_WIDTH = 80
BUTTON_HEIGHT = 25

## hàm vẽ button
def draw_button(pen, x, y, label):
    pen.penup()
    pen.goto(x, y)
    pen.fillcolor("blue")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(BUTTON_WIDTH)
        pen.right(90)
        pen.forward(BUTTON_HEIGHT)
        pen.right(90)
    pen.end_fill()
    pen.penup()
    pen.goto(x + BUTTON_WIDTH / 2, y - BUTTON_HEIGHT + 8)
    pen.color("white")
    pen.write(label, align="center", font=("Arial", 8, "bold"))  # Fixed: Removed invalid characters
    pen.color("black")


## giao diện màn hình
def redraw_base(pen, screen):
    screen.tracer(False)
    draw_grid(pen)
    draw_axes(pen)
    for b in buttons:
        draw_button(pen, b["x"], b["y"], b["label"])
    screen.update()
    screen.tracer(True)

## Hiển thị thông tin
def display_info(pen, shape_type, params):
    # Vẽ khung
    pen.penup()
    pen.goto(100, 260)
    pen.pendown()
    pen.pensize(2)
    pen.color("black")
    for _ in range(2):
        pen.forward(200)
        pen.right(90)
        pen.forward(80)
        pen.right(90)
    pen.penup()

    # Viết thông tin
    pen.goto(110, 240)
    pen.write("HIỂN THỊ TỌA ĐỘ", font=("Arial", 12, "bold"))

    pen.goto(110, 220)
    pen.write(f"Tâm I{I}", font=("Arial", 12, "normal"))

    pen.goto(110, 200)
    if shape_type == "sphere":
        pen.write(f"Bán kính R = {params['r']}", font=("Arial", 12, "normal"))
    elif shape_type == "box":
        pen.write(f"W = {params['w']}, H = {params['h']}, D = {params['d']}", font=("Arial", 12, "normal"))
    elif shape_type == "cube":
        pen.write(f"Cạnh = {params['size']}", font=("Arial", 12, "normal"))
    elif shape_type == "cylinder":
        pen.write(f"R = {params['r']}, H = {params['h']}", font=("Arial", 12, "normal"))


def on_click(x, y):
    global screen, pen, I
    for btn in buttons:
        bx, by = btn["x"], btn["y"]
        if bx <= x <= bx + BUTTON_WIDTH and by - BUTTON_HEIGHT <= y <= by:
            screen.clear()
            pen = setup_pen()
            redraw_base(pen, screen)

            origin_input = turtle.textinput("Tọa độ gốc", "Nhập (x,y,z), ví dụ: 0,0,0")
            if not origin_input:
                redraw_base(pen, screen)
                screen.update()
                screen.onclick(on_click)
                return
            try:
                origin = tuple(map(float, origin_input.replace("(", "").replace(")", "").replace(" ", "").split(',')))
                I = origin
            except ValueError:
                return

            screen.tracer(False)
            params = {}

            if btn["func"] == "box":
                w = float(turtle.textinput("Chiều rộng", "Nhập chiều rộng:") or 0)
                h = float(turtle.textinput("Chiều cao", "Nhập chiều cao:") or 0)
                d = float(turtle.textinput("Chiều sâu", "Nhập chiều sâu:") or 0)
                draw_box(pen, origin, w, h, d)
                params = {"w": w, "h": h, "d": d}

            elif btn["func"] == "sphere":
                r = float(turtle.textinput("Bán kính", "Nhập bán kính:") or 0)
                draw_sphere(pen, origin, r)
                params = {"r": r}

            elif btn["func"] == "cube":
                size = float(turtle.textinput("Cạnh", "Nhập độ dài cạnh:") or 0)
                draw_cube(pen, origin, size)
                params = {"size": size}

            elif btn["func"] == "cylinder":
                r = float(turtle.textinput("Bán kính", "Nhập bán kính đáy:") or 0)
                h = float(turtle.textinput("Chiều cao", "Nhập chiều cao:") or 0)
                draw_cylinder(pen, origin, r, h)
                params = {"r": r, "h": h}

            # Hiển thị thông tin và tâm I sau khi vẽ hình
            display_info(pen, btn["func"], params)

            ix2d, iy2d = cavalier_projection(*I)
            putpixel(pen, int(ix2d), int(iy2d), color="black")  # Vẽ dấu chấm tại Tâm I
            pen.goto(ix2d, iy2d)
            pen.dot(7, "black")  
            pen.goto(ix2d + 5, iy2d + 5)
            pen.write("I", font=("Arial", 10, "bold"))

            screen.update()
            screen.tracer(True)
            screen.onclick(on_click)
            
    if -280 <= x <= -200 and 100 <= y <= 150:  # Nút "Animation"
        turtle.bye()  # Đóng Turtle
        os.system(f"python \"{os.path.join(current_dir, 'MAIN.py')}\"")

def main():
    global screen, pen
    screen = setup_screen()
    pen = setup_pen()
    # Vẽ nút "Animation"
    redraw_base(pen, screen)
    draw_button(pen, -280, 150, "Animation")
    screen.onclick(on_click)
    screen.listen()  # Ensure the screen listens for events
    turtle.done()

if __name__ == "__main__":
    main()