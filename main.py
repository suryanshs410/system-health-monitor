import os
from monitor import disk_usage,folder_size
from largestfile import largest_files
from human_size import human_size
from datetime import datetime
folder = input("Enter folder path (press enter for the current folder):")
if folder == "":
    folder = "."
if not os.path.isdir(folder):
    print("Error:folder does not exist")
    exit()
timestamp = datetime.now()
total, used, free = disk_usage(folder)

print("Total storage:", round(total, 2),"GB")
print("Used storage:", round(used, 2),"GB")
print("Free storage:", round(free, 2),"GB")

from monitor import folder_size
size = folder_size(folder)
print("folder size:", human_size(size))

results = largest_files(folder)
print("\nFive largest files:")

for size,path in results:
    print(human_size(size),path)
print("System Health Report")
print("Date and Time",timestamp)
with open("health_log.txt", "a") as file:

    file.write(
        f"{timestamp} | "
        f"Folder: {folder} | "
        f"Total: {round(total, 2)} GB | "
        f"Used: {round(used, 2)} GB | "
        f"Free: {round(free, 2)} GB | "
        f"Folder Size: {human_size(size)}\n"
    )
