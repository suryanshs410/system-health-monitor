import os
from human_size import human_size
def largest_files(path,n=5):
    file_sizes= []
    for root,dirs,files in os.walk(path):
        for file in files:
            try:
                file_path= os.path.join(root,file)
                
                size= os.path.getsize(file_path)
                
                file_sizes.append((size,file_path))
            except OSError:
                continue
            
    file_sizes.sort(reverse=True)
    
    return file_sizes[:5]

def convert_size(size):
    if size >= 1024**3:
        return str(round(size/(1024**3),2))+"GB"
    elif size >= 1024**2:
        return str(round(size/(1024**2),2))+"MB"
    elif size >= 1024:
        return str(round(size/(1024),2))+"KB"
    else:
        return str(size)+"bytes"
from largestfile import largest_files
results = largest_files(".")
print(results)
