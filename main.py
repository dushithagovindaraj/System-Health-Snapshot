import os
import json
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck

with open("config.json") as f:
    config = json.load(f)

checks = [
    DiskSpaceCheck('Free Disk Space', 'C:/', config['min_free_percent']),
    FolderSizeCheck('Folder Size', config['watch_paths'][0], config['max_folder_mb']),
    LargeFileCheck('Large Files', config['watch_paths'][0], config['max_folder_mb'])
]

for check in checks:
    print(check.run())



history = []
if os.path.exists('history.json'):
  with open('history.json', 'r') as f:
    try:
      history = json.load(f)
    except:
      history = []

for check in checks:
  result = check.run()
  print(result)
  history.append(result)

with open('history.json', 'w') as f:
  json.dump(history[-50:], f, indent=2)