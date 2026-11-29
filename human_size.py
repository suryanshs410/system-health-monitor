def human_size(num_bytes):
    if num_bytes >= 1024**3:
        return str(round(num_bytes/(1024**3),2)) + "GB"

    elif num_bytes >= 1024**2:
        return str(round(num_bytes/(1024**2),2)) + "MB"

    elif num_bytes >= 1024:
        return str(round(num_bytes/(1024),2)) + "KB"

    else:
        return str(num_bytes) + "bytes"

