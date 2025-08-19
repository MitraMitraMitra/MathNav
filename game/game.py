from PIL import Image, ImageDraw
import math
import os
import create_map
from functions import get_function_for_level
from screeninfo import get_monitors


# img_path = os.path.abspath(os.path.join(os.getcwd(), "..", "maps"))
# img_name = os.listdir(img_path)[0]
# img = Image.open(os.path.abspath(os.path.join(os.getcwd(), "..", "maps", img_name)))

ship_radius = 30
number_of_triangles = 250
map_size = (get_monitors()[0].width, get_monitors()[0].height)
img = Image.new("RGB", (map_size[0], map_size[1]), "white")
print(map_size[0], map_size[1])
pixels = img.load()
d = ImageDraw.Draw(img)

ship_radius = 15
min_width = 50
max_width = 400
colour = (160, 100, 20)
seed = 100

# f = get_function_for_level("constant", map_size)
# f = get_function_for_level("sin", map_size)
# f = get_function_for_level("linear", map_size)
f = get_function_for_level("exponential", map_size)

triangles = create_map.generate_triangles(
    map_size, f, min_width, max_width, ship_radius, number_of_triangles, colour, seed
)
print("CREATED " + str(len(triangles)) + " TRIANGLES")

for triangle in triangles:
    create_map.draw_triangle(d, triangle, colour)

for x in range(0, map_size[0]):
    y = int(map_size[1] / 2 - f(x))
    if 0 < y and y < map_size[1]:
        pixels[x, int(map_size[1] / 2 - f(x))] = (0, 0, 0)

img.show()

"""
print(type(img))
img_path = os.path.abspath(os.path.join(os.getcwd(), "..", "maps"))
os.makedirs(img_path, exist_ok=True)
print(img_path)

filename = os.path.join(img_path, str(random.randint(1, 1_000_000)) + ".png")
# img.save(filename)
"""

"""
ship_radius = 15
map_size = img.size
frames = []
for x in range(0, map_size[0], 20):
    new_img = img.copy()
    d = ImageDraw.Draw(new_img)
    y = int(map_size[1] / 2 - f(x))
    d.ellipse(
        (x - ship_radius, y - ship_radius, x + ship_radius, y + ship_radius),
        outline="blue",
        fill="blue",
    )
    frames.append(new_img)
img.save("animation.gif", save_all=True, append_images=frames, duration=100)
"""
