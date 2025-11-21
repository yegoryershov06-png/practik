from PIL import Image, ImageDraw

# Создаём новое изображение (фон белый, размер 800x200)
image = Image.new("RGB", (800, 200), (255, 255, 255))
draw = ImageDraw.Draw(image)

# Рисуем букву "Е" (линии)
draw.line((50, 50, 100, 50), fill=(0, 0, 0), width=5)   # Верхняя линия
draw.line((50, 100, 100, 100), fill=(0, 0, 0), width=5) # Средняя линия
draw.line((50, 150, 100, 150), fill=(0, 0, 0), width=5) # Нижняя линия
draw.line((50, 50, 50, 150), fill=(0, 0, 0), width=5)   # Вертикальная линия

# Рисуем букву "Г" (линии)
draw.line((120, 50, 120, 150), fill=(0, 0, 0), width=5) # Вертикальная
draw.line((120, 50, 170, 50), fill=(0, 0, 0), width=5)  # Горизонтальная

# Рисуем букву "О" (эллипс)
draw.ellipse((190, 50, 240, 150), outline=(0, 0, 0), width=5) # Круг

# Рисуем букву "Р" (дуга и линии)
draw.line((260, 50, 260, 150), fill=(0, 0, 0), width=5) # Вертикальная
draw.arc((260, 50, 310, 100), start=0, end=180, fill=(0, 0, 0), width=5) # Верхняя дуга
draw.line((260, 100, 310, 150), fill=(0, 0, 0), width=5) # Диагональ

# Сохраняем в файл
image.save("name.png")
image.show()