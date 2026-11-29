import os
import shutil
from datetime import datetime

from human_size import human_size

def disk_usage(path):
    
    total,used,free= shutil.disk_usage(path)
    
    total_gb= total/(1024**3)
    used_gb= used/(1024**3)
    free_gb= free/(1024**3)

    return total_gb,used_gb,free_gb

def folder_size(path):

    total_size = 0

    for root , dirs , files in os.walk(path):
        for file in files:

            file_path = os.path.join(root, file)

            try:
                size = os.path.getsize(file_path)
                total_size += size
            except OSError:
                continue
    return total_size
print("testing folder size...")
print(folder_size("."))
print(human_size(52442880))
                    
