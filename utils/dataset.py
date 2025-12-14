from time import perf_counter
import random


def benchmark(name, task, *args):
    print(f"Benchmarking {name}...")
    start = perf_counter()
    task(*args)
    end = perf_counter()
    print(f"Took {end - start:.6f} seconds\n")


def generate(size, newtype):
    return newtype(range(size))


def read(data):
    for _ in data:
        pass


def inside_many(targets, data):
    for t in targets:
        t in data


def dataset():

    size = 10_000_000

    # --------- GERAÇÃO ----------
    benchmark("Tuple generate", generate, size, tuple)
    benchmark("List generate", generate, size, list)
    benchmark("Set generate", generate, size, set)
    benchmark("FrozenSet generate", generate, size, frozenset)

    # --------- ITERAÇÃO ----------
    data_tuple = generate(size, tuple)
    data_list = generate(size, list)
    data_set = generate(size, set)
    data_fset = generate(size, frozenset)

    benchmark("Tuple read", read, data_tuple)
    benchmark("List read", read, data_list)
    benchmark("Set read", read, data_set)
    benchmark("FrozenSet read", read, data_fset)

    # --------- BUSCA ----------
    tests = 1_000
    targets = [random.randint(0, size - 1) for _ in range(tests)]

    benchmark("Tuple inside", inside_many, targets, data_tuple)
    benchmark("List inside", inside_many, targets, data_list)
    benchmark("Set inside", inside_many, targets, data_set)
    benchmark("FrozenSet inside", inside_many, targets, data_fset)

dataset()

