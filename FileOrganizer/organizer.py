import os
import shutil
from pathlib import Path

# 定义扩展名对应的分类文件夹
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".md"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv", ".flv"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
}

def get_category(ext):
    """根据扩展名返回分类文件夹名，如果没有匹配则返回 'Others'"""
    ext = ext.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def organize_folder(folder_path):
    """整理指定文件夹内的所有文件"""
    folder = Path(folder_path)
    if not folder.exists():
        print(f"❌ 错误：文件夹 '{folder_path}' 不存在")
        return
    if not folder.is_dir():
        print(f"❌ 错误：'{folder_path}' 不是一个文件夹")
        return

    # 获取文件夹内所有文件（不包括子文件夹）
    files = [f for f in folder.iterdir() if f.is_file()]
    if not files:
        print(f"📭 文件夹 '{folder_path}' 内没有文件")
        return

    print(f"📂 正在整理文件夹: {folder_path}")
    moved_count = 0

    for file in files:
        ext = file.suffix  # 获取扩展名，如 .jpg
        category = get_category(ext)
        target_dir = folder / category  # 目标子文件夹路径

        # 如果目标文件夹不存在，则创建
        target_dir.mkdir(exist_ok=True)

        # 目标文件路径
        target_path = target_dir / file.name

        # 如果目标位置已经存在同名文件，则添加序号避免覆盖
        if target_path.exists():
            base = file.stem
            counter = 1
            while target_path.exists():
                new_name = f"{base}_{counter}{ext}"
                target_path = target_dir / new_name
                counter += 1

        # 移动文件
        shutil.move(str(file), str(target_path))
        print(f"  移动: {file.name} -> {category}/{target_path.name}")
        moved_count += 1

    print(f"\n✅ 整理完成！共移动 {moved_count} 个文件。")

if __name__ == "__main__":
    # 让用户输入文件夹路径
    path = input("请输入要整理的文件夹路径: ").strip()
    organize_folder(path)