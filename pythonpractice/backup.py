import os
import sys
import shutil
from datetime import datetime

source = sys.argv[1]
dest = sys.argv[2]

if not os.path.exists(source):
    print("Source folder not found")
    sys.exit()

if not os.path.exists(dest):
    os.makedirs(dest)

for file in os.listdir(source):
    s_path = os.path.join(source, file)

    if os.path.isfile(s_path):
        d_path = os.path.join(dest, file)

        if os.path.exists(d_path):
            name, ext = os.path.splitext(file)
            file = f"{name}_{datetime.now().strftime('%Y%m%d%H%M%S')}{ext}"
            d_path = os.path.join(dest, file)

        shutil.copy(s_path, d_path)
        print("Copied:", file)

print("Backup done")