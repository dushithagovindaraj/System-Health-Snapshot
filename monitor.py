import os
import shutil
from datetime import datetime


# 1. Get Disk Usage
def disk_usage():
    total, used, free = shutil.disk_usage("/")
    return total, used, free


# 2. Get Folder Size
def folder_size(folder_path):
    total_size = 0
    file_count = 0

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                if os.path.isfile(file_path):
                    total_size += os.path.getsize(file_path)
                    file_count += 1
            except OSError:
                continue

    return total_size, file_count


# 3. Find Largest Files
def largest_files(folder_path):
    file_list = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                if os.path.isfile(file_path):
                    size = os.path.getsize(file_path)
                    file_list.append((file_path, size))
            except OSError:
                continue

    file_list.sort(key=lambda x: x[1], reverse=True)

    return file_list[:5]


# 4. Convert Bytes to Human Readable Size
def human_size(size):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} PB"


# 5. Generate System Health Report
def generate_report(folder_path):
    total, used, free = disk_usage()
    size, count = folder_size(folder_path)
    largest = largest_files(folder_path)

    report = []

    report.append("SYSTEM HEALTH SNAPSHOT")
    report.append("=" * 30)
    report.append(f"Date and Time: {datetime.now()}")
    report.append("")
    report.append("DISK INFORMATION")
    report.append(f"Total Space: {human_size(total)}")
    report.append(f"Used Space: {human_size(used)}")
    report.append(f"Free Space: {human_size(free)}")
    report.append("")
    report.append("FOLDER INFORMATION")
    report.append(f"Folder: {folder_path}")
    report.append(f"Total Files: {count}")
    report.append(f"Folder Size: {human_size(size)}")
    report.append("")
    report.append("LARGEST 5 FILES")

    for path, file_size in largest:
        report.append(f"{path} - {human_size(file_size)}")

    return "\n".join(report)


# 6. Save Report to Log File
def save_log(report):
    with open("health_log.txt", "a", encoding="utf-8") as file:
        file.write(report + "\n\n")


# 7. Main Program
if __name__ == "__main__":
    folder_path = input("Enter folder path to scan: ")

    if os.path.isdir(folder_path):
        report = generate_report(folder_path)

        print(report)
        save_log(report)

        print("\nReport saved successfully!")
    else:
        print("Invalid folder path!")