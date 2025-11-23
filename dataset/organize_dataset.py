"""
Script để phân loại và đặt tên lại ảnh cho dataset YOLOv8
"""
import os
import sys
import shutil
from pathlib import Path
from PIL import Image
import random

# Fix encoding cho Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Cấu hình
SOURCE_DIR = Path(".")
TARGET_DIR = Path("yolov8_dataset")
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}

# Mapping tên thư mục cũ sang tên class mới (chuẩn hóa)
CLASS_MAPPING = {
    'air_pollution': 'air_pollution',
    'Congnghiep': 'industrial_pollution',
    'Khoibuilamduong': 'dust_pollution',
    'racthai': 'waste_pollution',
    'soil_pollution': 'soil_pollution',
    'water_pollution': 'water_pollution'
}

# Tỷ lệ chia dataset
TRAIN_RATIO = 0.7
VAL_RATIO = 0.2
TEST_RATIO = 0.1

def convert_to_jpg(image_path):
    """Chuyển đổi ảnh sang định dạng JPG"""
    try:
        img = Image.open(image_path)
        # Chuyển đổi sang RGB nếu là RGBA hoặc mode khác
        if img.mode in ('RGBA', 'LA', 'P'):
            rgb_img = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            rgb_img.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
            img = rgb_img
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        return img
    except Exception as e:
        print(f"Lỗi khi chuyển đổi {image_path}: {e}")
        return None

def get_all_images():
    """Lấy tất cả ảnh từ các thư mục nguồn"""
    images = []
    
    for class_folder in CLASS_MAPPING.keys():
        class_path = SOURCE_DIR / class_folder
        
        if not class_path.exists() or not class_path.is_dir():
            print(f"Thư mục không tồn tại: {class_folder}")
            continue
            
        print(f"\nĐang quét thư mục: {class_folder}")
        count = 0
        
        for file_path in class_path.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in IMAGE_EXTENSIONS:
                images.append({
                    'source': file_path,
                    'class': CLASS_MAPPING[class_folder],
                    'class_folder': class_folder
                })
                count += 1
        
        print(f"  - Tìm thấy {count} ảnh")
    
    return images

def organize_dataset(images):
    """Tổ chức và đặt tên lại ảnh"""
    # Tạo cấu trúc thư mục YOLOv8
    for split in ['train', 'val', 'test']:
        (TARGET_DIR / split / 'images').mkdir(parents=True, exist_ok=True)
        (TARGET_DIR / split / 'labels').mkdir(parents=True, exist_ok=True)
    
    # Đếm số lượng ảnh theo class
    class_counts = {}
    for img_info in images:
        class_name = img_info['class']
        class_counts[class_name] = class_counts.get(class_name, 0) + 1
    
    print(f"\n{'='*60}")
    print("THỐNG KÊ ẢNH THEO CLASS:")
    print(f"{'='*60}")
    for class_name, count in sorted(class_counts.items()):
        print(f"  {class_name:25s}: {count:4d} ảnh")
    print(f"{'='*60}\n")
    
    # Xáo trộn ngẫu nhiên
    random.shuffle(images)
    
    # Chia dataset
    total = len(images)
    train_end = int(total * TRAIN_RATIO)
    val_end = train_end + int(total * VAL_RATIO)
    
    train_images = images[:train_end]
    val_images = images[train_end:val_end]
    test_images = images[val_end:]
    
    print(f"Chia dataset:")
    print(f"  - Train: {len(train_images)} ảnh ({len(train_images)/total*100:.1f}%)")
    print(f"  - Val:   {len(val_images)} ảnh ({len(val_images)/total*100:.1f}%)")
    print(f"  - Test:  {len(test_images)} ảnh ({len(test_images)/total*100:.1f}%)")
    print()
    
    # Đếm số ảnh đã xử lý theo class
    class_counters = {}
    
    def process_images(split_images, split_name):
        """Xử lý và copy ảnh cho một split"""
        print(f"\nĐang xử lý {split_name.upper()} dataset...")
        
        for idx, img_info in enumerate(split_images, 1):
            source_path = img_info['source']
            class_name = img_info['class']
            
            # Đếm và tạo tên mới
            if class_name not in class_counters:
                class_counters[class_name] = 0
            class_counters[class_name] += 1
            
            # Tên file mới: class_name_001.jpg
            new_filename = f"{class_name}_{class_counters[class_name]:04d}.jpg"
            target_path = TARGET_DIR / split_name / 'images' / new_filename
            
            # Chuyển đổi và lưu ảnh
            img = convert_to_jpg(source_path)
            if img:
                img.save(target_path, 'JPEG', quality=95)
                
                if idx % 10 == 0:
                    print(f"  Đã xử lý {idx}/{len(split_images)} ảnh...")
            else:
                print(f"  Lỗi: Không thể xử lý {source_path}")
    
    # Xử lý từng split
    process_images(train_images, 'train')
    process_images(val_images, 'val')
    process_images(test_images, 'test')
    
    # Tạo file data.yaml cho YOLOv8
    create_yaml_file(class_counts)
    
    print(f"\n{'='*60}")
    print("HOÀN TẤT!")
    print(f"{'='*60}")
    print(f"Dataset đã được tạo tại: {TARGET_DIR.absolute()}")
    print(f"\nCấu trúc:")
    print(f"  yolov8_dataset/")
    print(f"    ├── train/")
    print(f"    │   ├── images/")
    print(f"    │   └── labels/")
    print(f"    ├── val/")
    print(f"    │   ├── images/")
    print(f"    │   └── labels/")
    print(f"    ├── test/")
    print(f"    │   ├── images/")
    print(f"    │   └── labels/")
    print(f"    └── data.yaml")
    print()

def create_yaml_file(class_counts):
    """Tạo file data.yaml cho YOLOv8"""
    classes = sorted(class_counts.keys())
    
    yaml_content = f"""# Dataset configuration for YOLOv8
path: {TARGET_DIR}  # dataset root dir
train: train/images  # train images (relative to 'path')
val: val/images  # val images (relative to 'path')
test: test/images  # test images (optional, relative to 'path')

# Classes
names:
"""
    for idx, class_name in enumerate(classes):
        yaml_content += f"  {idx}: {class_name}\n"
    
    yaml_path = TARGET_DIR / 'data.yaml'
    with open(yaml_path, 'w', encoding='utf-8') as f:
        f.write(yaml_content)
    
    print(f"\nĐã tạo file cấu hình: {yaml_path}")

def main():
    """Hàm chính"""
    print("="*60)
    print("PHÂN LOẠI VÀ ĐẶT TÊN LẠI ẢNH CHO YOLOV8 DATASET")
    print("="*60)
    
    # Kiểm tra thư mục đích
    if TARGET_DIR.exists():
        print(f"\nThư mục {TARGET_DIR} đã tồn tại. Đang xóa...")
        shutil.rmtree(TARGET_DIR)
        print("Đã xóa thư mục cũ.\n")
    
    # Lấy tất cả ảnh
    print("\nĐang quét ảnh...")
    images = get_all_images()
    
    if not images:
        print("\nKhông tìm thấy ảnh nào!")
        return
    
    print(f"\nTổng cộng: {len(images)} ảnh")
    
    # Tổ chức dataset
    organize_dataset(images)

if __name__ == "__main__":
    # Set random seed để có thể reproduce
    random.seed(42)
    main()

