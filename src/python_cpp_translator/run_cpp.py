"""Write C++ to file, compile and run."""
import platform
import subprocess
from pathlib import Path

from .translate import COMPILE_CMD, RUN_CMD


def write_main_cpp(cpp: str, path: str = "main.cpp") -> None:
    path_obj = Path(path)
    path_obj.parent.mkdir(parents=True, exist_ok=True)
    with open(path_obj, "w", encoding="utf-8") as f:
        f.write(cpp)


def compile_and_run(cpp: str, cpp_path: str | None = None) -> tuple[str, float]:
    """Write cpp to file, compile and run from the file's directory. cpp_path defaults to main.cpp in cwd."""
    path = Path(cpp_path) if cpp_path else Path("main.cpp")
    write_main_cpp(cpp, str(path))
    work_dir = str(path.resolve().parent)
    # Build compile/run commands with paths relative to work_dir
    cpp_name = path.name
    exe_name = "main.exe" if platform.system() == "Windows" else "main"
    compile_cmd = ["clang++", "-std=c++17", "-O2", "-DNDEBUG", cpp_name, "-o", exe_name]
    if platform.system() != "Windows":
        compile_cmd = ["clang++", "-std=c++17", "-Ofast", "-DNDEBUG", cpp_name, "-o", exe_name]
    run_cmd = [exe_name] if platform.system() == "Windows" else ["./" + exe_name]
    try:
        subprocess.run(compile_cmd, check=True, capture_output=True, cwd=work_dir)
    except subprocess.CalledProcessError as e:
        return e.stderr.decode() or "Compilation failed", -1.0
    except FileNotFoundError:
        return "Compiler not found (install clang++ or g++)", -1.0

    try:
        result = subprocess.run(run_cmd, capture_output=True, text=True, timeout=60, cwd=work_dir)
        out = (result.stdout or "") + (result.stderr or "")
        import re
        m = re.search(r"Execution Time:\s*([\d.]+)", out)
        elapsed = float(m.group(1)) if m else 0.0
        return out.strip(), elapsed
    except subprocess.TimeoutExpired:
        return "Run timed out", -1.0
    except Exception as e:
        return str(e), -1.0
