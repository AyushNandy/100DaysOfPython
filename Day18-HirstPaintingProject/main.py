#Challenge: Use the colorgram package to get the colors of the refrence image

import colorgram

colors=colorgram.extract('ImageRefrence.jpg',20)
my_colors = []

# We need to have a loop which isolates the RGB values of the colors.
for color in colors:
    r=color.rgb.r
    g=color.rgb.g
    b=color.rgb.b
    rgb_tuple=(r,g,b)
    my_colors.append(rgb_tuple)

print(my_colors)
#Once we get our color list we need to delete the redundant values which will give us white.
color_list = [(208, 160, 81), (54, 89, 131), (144, 91, 40), (140, 26, 48), (222, 206, 108), (133, 177, 203), (46, 56, 103), (158, 45, 84), (167, 160, 38), (128, 189, 143), (83, 20, 44), (36, 42, 69), (187, 93, 106), (186, 140, 171), (84, 125, 181), (88, 157, 91)]
