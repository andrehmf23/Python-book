import runpy
import os

def run(i: int):
    print("|======================[" + str(i) + "]======================|\n")

    path = __file__[:__file__.rfind("Python-book")]
    path = os.path.join(path, 'Python-book', 'utils')

    data = os.listdir(path)
    data = [file for file in data if not file.startswith('__')]

    if i <= len(data) and i > 0:
        runpy.run_path(os.path.join(path, data[i-1]))