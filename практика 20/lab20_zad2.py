from PIL import Image, ImageDraw

# Создаём изображение с интересным пейзажем
image = Image.new("RGB", (800, 400), (135, 206, 235))  # Голубое небо
draw = ImageDraw.Draw(image)

# Зелёная трава
draw.rectangle([0, 300, 800, 400], fill=(34, 139, 34))

# Горы
draw.polygon([100, 300, 200, 100, 300, 300], fill=(128, 128, 128))
draw.polygon([250, 300, 400, 150, 500, 300], fill=(105, 105, 105))
draw.polygon([450, 300, 600, 100, 700, 300], fill=(119, 136, 153))

# Солнце
draw.ellipse([600, 50, 700, 150], fill=(255, 215, 0))

# Дерево
draw.rectangle([350, 250, 380, 300], fill=(139, 69, 19))  # Ствол
draw.ellipse([320, 200, 410, 250], fill=(0, 128, 0))  # Крона

# Озеро
draw.ellipse([0, 300, 800, 400], fill=(0, 0, 255))

# Сохраняем и показываем
image.save("interesting_landscape.png")
image.show()