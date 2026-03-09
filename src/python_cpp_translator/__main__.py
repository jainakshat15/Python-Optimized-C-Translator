"""CLI for Python → C++ translator."""
import argparse
from pathlib import Path
from .translate import translate, get_system_info
from .run_cpp import write_main_cpp, compile_and_run

# Project root: output stays inside project
_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

DEFAULT_PYTHON = '''
import time

def calculate(iterations, param1, param2):
    result = 1.0
    for i in range(1, iterations+1):
        j = i * param1 - param2
        result -= (1/j)
        j = i * param1 + param2
        result += (1/j)
    return result

start_time = time.time()
result = calculate(200_000_000, 4, 1) * 4
end_time = time.time()

print(f"Result: {result:.12f}")
print(f"Execution Time: {(end_time - start_time):.6f} seconds")
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=str, help="Path to Python file")
    parser.add_argument("--model", default="gpt-4.1-mini", help="Model name")
    parser.add_argument("--no-run", action="store_true", help="Only generate C++, do not compile/run")
    parser.add_argument("--output", default=None, help="Output C++ file (default: project root / main.cpp)")
    args = parser.parse_args()

    output_path = args.output
    if output_path is None:
        output_path = str(_PROJECT_ROOT / "main.cpp")

    if args.file:
        python_code = Path(args.file).read_text(encoding="utf-8")
    else:
        python_code = DEFAULT_PYTHON.strip()

    print("Translating to C++...")
    cpp = translate(python_code, model=args.model)
    write_main_cpp(cpp, output_path)
    print(f"C++ written to {output_path}")
    print("\n--- C++ code ---\n")
    print(cpp[:2000] + ("..." if len(cpp) > 2000 else ""))

    if not args.no_run:
        print("\nCompiling and running...")
        out, elapsed = compile_and_run(cpp, output_path)
        print(out)
        if elapsed >= 0:
            print(f"\nExecution time: {elapsed:.6f} seconds")


if __name__ == "__main__":
    main()
