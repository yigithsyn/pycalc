#!/usr/bin/env python3
"""Build the PyCalc LibreOffice extension package."""

import os
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def _program_dir():
    configured = os.environ.get("LIBREOFFICE_PROGRAM_DIR")
    candidates = [Path(configured)] if configured else []

    for executable in ("soffice", "libreoffice"):
        path = shutil.which(executable)
        if path:
            candidates.append(Path(path).resolve().parent)

    program_name = "program"
    for base in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)")):
        if base:
            candidates.append(Path(base) / "LibreOffice" / program_name)

    candidates.extend(
        (
            Path("/usr/lib/libreoffice/program"),
            Path("/usr/lib64/libreoffice/program"),
            Path("/usr/local/lib/libreoffice/program"),
        )
    )
    for candidate in candidates:
        if (candidate / "types.rdb").is_file():
            return candidate

    raise SystemExit(
        "LibreOffice types.rdb not found; set LIBREOFFICE_PROGRAM_DIR to "
        "LibreOffice's program directory."
    )


def _unoidl_writer(program_dir):
    configured = os.environ.get("LIBREOFFICE_SDK_BIN")
    candidates = [Path(configured)] if configured else []
    candidates.extend(
        (
            program_dir.parent / "sdk" / "bin",
            program_dir / "sdk" / "bin",
        )
    )
    executable_names = ("unoidl-write", "unoidl-write.exe")
    for directory in candidates:
        for name in executable_names:
            executable = directory / name
            if executable.is_file():
                return executable
    for name in executable_names:
        executable = shutil.which(name)
        if executable:
            return Path(executable)

    raise SystemExit(
        "LibreOffice SDK unoidl-write not found; install the SDK or set "
        "LIBREOFFICE_SDK_BIN to its bin directory."
    )


def build():
    program_dir = _program_dir()
    writer = _unoidl_writer(program_dir)
    output_dir = ROOT / "dist"
    output_dir.mkdir(exist_ok=True)
    package_path = output_dir / "PyCalc.oxt"

    with tempfile.TemporaryDirectory(prefix="pycalc-build-") as temp_dir:
        registry_path = Path(temp_dir) / "PyCalc.rdb"
        subprocess.run(
            [
                str(writer),
                str(program_dir / "types.rdb"),
                str(ROOT / "PyCalc.idl"),
                str(registry_path),
            ],
            check=True,
        )
        if registry_path.stat().st_size == 0:
            raise RuntimeError("UNO type registry generation produced no output.")

        with zipfile.ZipFile(package_path, "w", zipfile.ZIP_DEFLATED) as package:
            package.write(ROOT / "META-INF" / "manifest.xml", "META-INF/manifest.xml")
            package.write(ROOT / "description.xml", "description.xml")
            package.write(ROOT / "CalcAddIn.xcu", "CalcAddIn.xcu")
            package.write(ROOT / "PyCalc.py", "PyCalc.py")
            package.write(ROOT / "PyCalc.idl", "PyCalc.idl")
            package.write(registry_path, "PyCalc.rdb")

    print(f"Built {package_path}")


if __name__ == "__main__":
    build()
