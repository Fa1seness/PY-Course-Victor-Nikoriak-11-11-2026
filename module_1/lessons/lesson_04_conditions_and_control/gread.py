import subprocess
import sys


def run(*args, stdin=""):
    """Запустити python-файл з аргументами, як у терміналі; повернути надрукований текст."""
    result = subprocess.run([sys.executable, *args], input=stdin,
                            capture_output=True, text=True)
    return result.stdout + result.stderr
