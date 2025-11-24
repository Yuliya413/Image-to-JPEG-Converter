from PIL import Image
import os
import glob

def convert_to_jpeg(input_folder, output_folder, min_size=(800, 600), max_size=1280, max_file_size_mb=10):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    supported_formats = ['*.png', '*.bmp', '*.gif', '*.tiff', '*.webp', '*.jpg', '*.jpeg']
    image_files = []
    for format in supported_formats:
        image_files.extend(glob.glob(os.path.join(input_folder, format)))

    for input_path in image_files:
        try:
            img = Image.open(input_path)
            
            # Обработка для всех форматов включая JPEG
            if img.mode == 'RGBA':
                img = img.convert('RGB')

            width, height = img.size
            if width < min_size[0] or height < min_size[1]:
                ratio = max(min_size[0] / width, min_size[1] / height)
                new_size = (int(width * ratio), int(height * ratio))
                img = img.resize(new_size, Image.LANCZOS)

            img.thumbnail((max_size, max_size), Image.LANCZOS)

            file_name = os.path.splitext(os.path.basename(input_path))[0] + ".jpg"
            output_path = os.path.join(output_folder, file_name)

            quality = 100
            while True:
                img.save(output_path, 'JPEG', quality=quality, optimize=True)
                file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
                if file_size_mb <= max_file_size_mb or quality <= 70:
                    break
                quality -= 5

            final_img = Image.open(output_path)
            final_width, final_height = final_img.size
            if final_width < 800 or final_height < 600:
                print(f"Попередження: {output_path} має роздільну здатність {final_width}x{final_height}, що менше 800x600")

            print(f"Оброблено: {input_path} -> {output_path} (Розмір: {file_size_mb:.2f} МБ, Якість: {quality}, Роздільна здатність: {final_width}x{final_height})")

        except Exception as e:
            print(f"Помилка при обробці {input_path}: {e}")