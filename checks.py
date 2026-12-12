import os
import shutil


class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed"
        }


class DiskSpaceCheck(Check):
    def __init__(self, name, path, threshold):
        super().__init__(name)
        self.path = path
        self.threshold = threshold

    def run(self):
        total, used, free = shutil.disk_usage(self.path)
        free_pct = (free / total) * 100
        if free_pct < self.threshold:
            return {'name': self.name, 'status': 'WARN', 'detail': f'Free space low: {free_pct:.1f}%'}
        return {'name': self.name, 'status': 'OK', 'detail': f'Free space normal: {free_pct:.1f}%'}


class FolderSizeCheck(Check):
    def __init__(self, name, path, threshold):
        super().__init__(name)
        self.path = path
        self.threshold = threshold

    def run(self):
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(self.path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    if not os.path.islink(filepath):
                        total_size += os.path.getsize(filepath)
        except OSError as error:
            return {'name': self.name, 'status': 'ERROR', 'detail': f'Error scanning folder: {error}'}

        size_mb = total_size / (1024 * 1024)
        if size_mb > self.threshold:
            return {'name': self.name, 'status': 'WARN', 'detail': f'Folder size: {size_mb:.1f} MB'}
        return {'name': self.name, 'status': 'OK', 'detail': f'Folder size: {size_mb:.1f} MB'}


class LargeFileCheck(Check):
    def __init__(self, name, path, threshold):
        super().__init__(name)
        self.path = path
        self.threshold = threshold

    def run(self):
        large_files = []
        for root, dirs, files in os.walk(self.path):
            for filename in files:
                filepath = os.path.join(root, filename)
                try:
                    if os.path.getsize(filepath) > self.threshold * 1024 * 1024:
                        large_files.append(filename)
                except OSError:
                    continue
        if large_files:
            return {'name': self.name, 'status': 'WARN', 'detail': f'Large files: {", ".join(large_files[:3])}'}
        return {'name': self.name, 'status': 'OK', 'detail': 'No large files'}