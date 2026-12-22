import csv
from pathlib import Path
from time import perf_counter

from algopack import generators
from algopack.sorting import insertion_sort, merge_sort

SIZES = [100, 1000, 10000]
REPEATS = 5
GENERATORS = [
    generators.random_data,
    generators.sorted_data,
    generators.reversed_data,
    generators.nearly_sorted_data,
    generators.few_unique_data,
]


def measure(sort_function, numbers):
    """Среднее время сортировки в миллисекундах."""
    total = 0
    for _ in range(REPEATS):
        data = numbers.copy()
        start = perf_counter()
        sort_function(data)
        total += perf_counter() - start
    return total / REPEATS * 1000


def main():
    Path("reports").mkdir(exist_ok=True)
    with open("reports/benchmark.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["dataset", "size", "insertion_ms", "merge_ms"])

        for generator in GENERATORS:
            for size in SIZES:
                numbers = generator(size, seed=42)
                writer.writerow([
                    generator.__name__,
                    size,
                    round(measure(insertion_sort, numbers), 3),
                    round(measure(merge_sort, numbers), 3),
                ])

    print("Результаты сохранены в reports/benchmark.csv")


if __name__ == "__main__":
    main()