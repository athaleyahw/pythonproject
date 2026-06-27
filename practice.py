from PIL import Image, ImageFilter

img1 = Image.open("photos/beach.jpg")
img1.show()
img1.save("photos.save/beach_copy.jpg")

img2 = Image.open("photos/fruit.jpg")
img2 = img2.resize((300,300))
img2.show()
img2.save("photos.save/fruit_copy.jpg")

img3 = Image.open("photos/googlephoto.png")
img3 = img3.rotate(90)
img3.show()
img3.save("photos.save/googlephoto_copy.png")
img4 = Image.open("photos/rainbow.jpg")
img4 = img4.convert("L")
img4.show()
img4.save("photos.save/rainbow_copy.jpg")

img5 = Image.open("photos/redtree.jpg")
img5 = img5.filter(ImageFilter.BLUR)
img5.show()
img5.save("photos.save/redtree_copy.jpg")
