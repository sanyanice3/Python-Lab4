"""Benchmark сортировок: CSV и Markdown-отчёт."""
import argparse
import csv
import platform
import statistics
import time
from pathlib import Path

from . import generators as g
from .sorting import insertion_sort, merge_sort

ALGORITHMS = {"insertion_sort": insertion_sort, "merge_sort": merge_sort}
DATASETS = {
    "random": g.random_data, "sorted": g.sorted_data,
    "reversed": g.reversed_data, "nearly_sorted": g.nearly_sorted_data,
    "few_unique": g.few_unique_data,
}


def measure(function, data: list, repeats: int) -> float:
    """Медиана времени в секундах, копирование входа не измеряется."""
    times = []
    for _ in range(repeats):
        copy = data.copy()
        start = time.perf_counter()
        function(copy)
        times.append(time.perf_counter() - start)
    return statistics.median(times)


def run(sizes: list[int], repeats: int, seed: int) -> list[dict]:
    rows = []
    for dataset, generate in DATASETS.items():
        for n in sizes:
            data = generate(n, seed)
            for name, function in ALGORITHMS.items():
                seconds = measure(function, data, repeats)
                rows.append({"algorithm": name, "dataset": dataset, "n": n,
                             "median_s": f"{seconds:.6f}"})
    return rows


def write_reports(rows: list[dict], directory: Path, repeats: int, seed: int) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    with open(directory / "benchmark.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Результаты benchmark", "",
        f"Python {platform.python_version()}, {platform.system()}; "
        f"повторов: {repeats}; seed: {seed}; медиана, секунды.", "",
        "| Алгоритм | Набор | n | Время, с | Рост к предыдущему n |",
        "|---|---|---:|---:|---:|",
    ]
    previous = {}
    for row in sorted_by_group(rows):
        group = row["algorithm"], row["dataset"]
        seconds = float(row["median_s"])
        ratio = f"×{seconds / previous[group]:.1f}" if previous.get(group) else "—"
        previous[group] = seconds
        lines.append(f"| {group[0]} | {group[1]} | {row['n']} | {row['median_s']} | {ratio} |")
    lines += [
        "", "## Ожидаемая сложность", "",
        "При увеличении n в 10 раз:", "",
        "- O(n²) даёт рост примерно ×100: insertion_sort на random, reversed, few_unique;",
        "- O(n) даёт примерно ×10: insertion_sort на sorted;",
        "- O(n log n) даёт примерно ×13–15: merge_sort на любых наборах;",
        "- nearly_sorted для insertion_sort близок к O(n): инверсий не больше n/100.",
        "", "На малых n заметны накладные расходы и шум таймера.",
    ]
    (directory / "benchmark.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def sorted_by_group(rows: list[dict]) -> list[dict]:
    """Упорядочить строки отчёта своей же сортировкой."""
    return merge_sort(rows, key=lambda r: (r["algorithm"], r["dataset"], r["n"]))


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark сортировок")
    parser.add_argument("--sizes", type=int, nargs="+", default=[100, 1000, 10000])
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=Path, default=Path("reports"))
    args = parser.parse_args()
    if args.repeats < 5:
        parser.error("нужно не менее 5 повторов")
    if min(args.sizes) < 0:
        parser.error("размеры должны быть неотрицательными")
    rows = run(args.sizes, args.repeats, args.seed)
    write_reports(rows, args.out, args.repeats, args.seed)
    print(f"Отчёты сохранены в {args.out}")


if __name__ == "__main__":
    main()
