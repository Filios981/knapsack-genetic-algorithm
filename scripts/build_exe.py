"""Buduje wersje .exe dla komputera bez Pythona (PyInstaller).

Użycie:

    .venv\\Scripts\\python.exe scripts\\build_exe.py

Wynik w katalogu dist/:
- ProblemPlecakowy.exe — jeden plik do pobrania i uruchomienia (przykładowe dane spakowane w środku);
  przy każdym starcie rozpakowuje się do folderu tymczasowego, więc uruchamia się kilka sekund dłużej,
- ProblemPlecakowy/ — folder z plikiem ProblemPlecakowy.exe, bibliotekami (PyQt6, matplotlib) i katalogiem
  samples/; uruchamia się szybciej. To samo spakowane do ProblemPlecakowy.zip.
Oba warianty z oknem bez konsoli (--windowed).
"""

import shutil
import sys
from pathlib import Path

import PyInstaller.__main__

PROJECT_DIR = Path(__file__).resolve().parent.parent
NAME = "ProblemPlecakowy"
DIST_DIR = PROJECT_DIR / "dist"
BUILD_DIR = PROJECT_DIR / "build"
SAMPLES_DIR = PROJECT_DIR / "samples"
# Moduły niepotrzebne aplikacji — mniejsza paczka (narzędzia testowe, inne biblioteki okienkowe).
EXCLUDED_MODULES = ("tkinter", "pytest", "pytestqt", "PyInstaller", "IPython", "PySide6", "PyQt5")


def run_pyinstaller(mode: str, *extra: str) -> None:
    """mode: --onefile albo --onedir."""
    work_dir = BUILD_DIR / mode.removeprefix("--")
    arguments = [
        str(PROJECT_DIR / "knapsack" / "__main__.py"),
        "--name",
        NAME,
        mode,
        "--windowed",
        "--noconfirm",
        "--clean",
        "--paths",
        str(PROJECT_DIR),
        "--distpath",
        str(DIST_DIR),
        "--workpath",
        str(work_dir),
        "--specpath",
        str(work_dir),
        *extra,
    ]
    for module in EXCLUDED_MODULES:
        arguments += ["--exclude-module", module]
    PyInstaller.__main__.run(arguments)


def main() -> int:
    # Jeden plik: przykładowe dane w środku .exe (samples_dir w gui/main_window.py szuka ich w sys._MEIPASS).
    run_pyinstaller("--onefile", "--add-data", f"{SAMPLES_DIR};samples")
    single_exe = DIST_DIR / f"{NAME}.exe"

    # Folder: samples/ obok .exe, żeby użytkownik widział przykładowe dane.
    run_pyinstaller("--onedir")
    app_dir = DIST_DIR / NAME
    shutil.copytree(SAMPLES_DIR, app_dir / "samples", dirs_exist_ok=True)
    archive = shutil.make_archive(str(DIST_DIR / NAME), "zip", DIST_DIR, NAME)

    size_mb = sum(path.stat().st_size for path in app_dir.rglob("*") if path.is_file()) / 1e6
    print(f"Jeden plik: {single_exe} ({single_exe.stat().st_size / 1e6:.0f} MB)")
    print(f"Folder: {app_dir} ({size_mb:.0f} MB)\nArchiwum: {archive}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
