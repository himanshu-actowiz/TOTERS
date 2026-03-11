import os 
import json
import gzip

def read_gzip_files(path: str):
    files = os.listdir(path)

    for file in files:
        if file.endswith('.gz'):
            file_name = os.path.join(path, file)

            try:
                with gzip.open(file_name, 'rt', encoding='utf-8') as f:
                    yield json.load(f)
            except:
                continue