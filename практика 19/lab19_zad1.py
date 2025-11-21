from pathlib import Path
from PIL import Image


def average_color(img: Image.Image):
    """
    Вычисление среднего цвета с целочисленным делением
    """
    img_rgb = img.convert("RGB")
    pixels = list(img_rgb.getdata())
    num_pixels = len(pixels)

    if num_pixels == 0:
        raise ValueError("Изображение пустое")

    r_sum = g_sum = b_sum = 0
    for r, g, b in pixels:
        r_sum += r
        g_sum += g
        b_sum += b

    avg_r = r_sum // num_pixels
    avg_g = g_sum // num_pixels
    avg_b = b_sum // num_pixels

    return (avg_r, avg_g, avg_b)


def create_solid_image(size, color):
    return Image.new("RGB", size, color)


def main(input_path: Path, output_path: Path):
    if not input_path.exists():
        raise FileNotFoundError(f"Файл не найден: {input_path}")

    img = Image.open(input_path)
    avg_col = average_color(img)

    print(f"Средний цвет изображения: RGB{avg_col}")

    new_img = create_solid_image(img.size, avg_col)

    new_img.show(title="Средний цвет")

    new_img.save(output_path)
    print(f"Изображение сохранено: {output_path}")


inp = Path("zad 1.png")
outp = Path("zad 2.png")

if __name__ == "__main__":
    main(inp, outp)