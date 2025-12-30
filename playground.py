from dataclasses import dataclass  # Convenient class boilerplate (auto __init__, __repr__, etc.)
from pathlib import Path  # Path handling that works across OSes
from typing import Iterable  # Type hint for any iterable of ints

DATA_PATH = Path(__file__).with_suffix(".data.txt")  # e.g., playground.data.txt alongside the script


@dataclass
class Task:
    title: str  # Short label
    done: bool = False  # Default to not done

    def mark_done(self) -> None:
        self.done = True  # Mutate the instance


def greet(name: str) -> str:
    return f"Hello, {name}!"  # f-string formatting


def squares(numbers: Iterable[int]) -> list[int]:
    return [n * n for n in numbers if n % 2 == 0]  # List comprehension with a filter


def fib(limit: int):
    a, b = 0, 1  # Seed values
    for _ in range(limit):  # Loop a fixed number of times
        yield a  # Generators use yield to produce a sequence lazily
        a, b = b, a + b  # Tuple unpacking for next pair


def read_or_init(path: Path) -> str:
    if not path.exists():  # On first run, create a file
        path.write_text("first run\n", encoding="utf-8")
    return path.read_text(encoding="utf-8")  # Return whole file contents


def main() -> None:
    print(greet("Coder"))  # Call a function and display the result

    nums = list(range(6))  # Build a list [0, 1, 2, 3, 4, 5]
    print("Numbers:", nums)
    print("Even squares:", squares(nums))  # Pass list into function

    print("First 8 Fibonacci numbers:", list(fib(8)))  # Materialize generator into a list

    tasks = [Task("learn functions"), Task("write a script"), Task("take a break")]  # Build objects
    tasks[1].mark_done()  # Mark one as complete
    for t in tasks:
        status = "[done]" if t.done else "[todo]"  # Ternary expression
        print(f"{status} {t.title}")  # f-string again

    data = read_or_init(DATA_PATH)  # Ensure file exists and read it
    with DATA_PATH.open("a", encoding="utf-8") as fh:  # Context manager auto-closes file
        fh.write("another line\n")  # Append one line per run
    print("Data file contents:")
    print(data.rstrip())  # Strip trailing newline for cleaner output

    lengths = {t.title: len(t.title) for t in tasks}  # Dictionary comprehension
    print("Title lengths:", lengths)


if __name__ == "__main__":
    main()  # Only runs when executed as a script
