"""Call LLM to translate Python to C++."""
import os
import platform
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

SYSTEM = """
Your task is to convert Python code into high performance C++ code.
Respond only with C++ code. Do not provide any explanation other than occasional comments.
The C++ response needs to produce an identical output in the fastest possible time.
"""

COMPILE_CMD = ["clang++", "-std=c++17", "-Ofast", "-DNDEBUG", "main.cpp", "-o", "main"]
if platform.system() == "Windows":
    COMPILE_CMD = ["clang++", "-std=c++17", "-O2", "-DNDEBUG", "main.cpp", "-o", "main.exe"]
RUN_CMD = ["./main"] if platform.system() != "Windows" else ["./main.exe"]


def get_system_info() -> str:
    return f"Platform: {platform.system()} {platform.machine()}"


def user_prompt(python_code: str) -> str:
    return f"""
Port this Python code to C++ with the fastest possible implementation that produces identical output in the least time.
The system information is:
{get_system_info()}
Your response will be written to a file called main.cpp and then compiled and executed.
Respond only with C++ code.

Python code to port:

```python
{python_code}
```
"""


def translate(python_code: str, model: str = "gpt-4.1-mini") -> str:
    client = OpenAI()
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": user_prompt(python_code)},
        ],
    )
    cpp = (response.choices[0].message.content or "").strip()
    cpp = cpp.replace("```cpp", "").replace("```", "").strip()
    return cpp
