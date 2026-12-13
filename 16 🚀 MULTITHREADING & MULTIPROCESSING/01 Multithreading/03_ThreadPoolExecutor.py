import time
from concurrent.futures import ThreadPoolExecutor


def download(file):
    time.sleep(2)
    return f"{file} done!"


files = ["a.zip", "b.zip", "c.zip"]


with ThreadPoolExecutor(max_workers=len(files)) as executor:
    results = executor.map(download, files)


for result in results:
    print(result)
