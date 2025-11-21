from pathlib import Path
from PIL import Image, ImageOps


def convert_to_grayscale(img: Image.Image):
    return img.convert("L")


def mirror_image(img: Image.Image):
    return ImageOps.mirror(img)


def resize_image(img: Image.Image, scale=0.5):
    new_size = (int(img.width * scale), int(img.height * scale))
    return img.resize(new_size, Image.LANCZOS)


def create_combined_image(original, grayscale, mirror, small, output_path: Path):
    target_size = original.size
    grayscale = grayscale.resize(target_size, Image.LANCZOS).convert("RGB")
    mirror = mirror.resize(target_size, Image.LANCZOS)
    small = small.resize(target_size, Image.LANCZOS)

    combined_width = target_size[0] * 2
    combined_height = target_size[1] * 2
    combined = Image.new("RGB", (combined_width, combined_height))

    combined.paste(original, (0, 0))
    combined.paste(grayscale, (target_size[0], 0))
    combined.paste(mirror, (0, target_size[1]))
    combined.paste(small, (target_size[0], target_size[1]))

    combined.save(output_path)
    combined.show(title="Объединённое изображение")


def main(input_path: Path, output_path: Path):
    if not input_path.exists():
        raise FileNotFoundError(f"Файл не найден: {input_path}")

    img = Image.open(input_path).convert("RGB")

    grayscale = convert_to_grayscale(img)
    mirror = mirror_image(img)
    small = resize_image(img)

    create_combined_image(img, grayscale, mirror, small, output_path)


inp = Path("zad1.png")
out = Path("zad2_combined.png")

if __name__ == "__main__":
    main(inp, out)