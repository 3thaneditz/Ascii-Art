from PIL import Image 

gscale = r"$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~i!lI;:,\"^`'. "

image = Image.open("testImage.jpeg").convert('L')

for i in range(image.size[0]):
    for j in range(image.size[1]):
        print(i, j)