# PyCalc

PyCalc is a Python UNO Calc Add-In. It exposes these functions:

| Calc function | Behavior |
| --- | --- |
| `PY_MATH.SQRT(value)` | Square root of a non-negative number |
| `PY_MATH.POW(base; exponent)` | `base` raised to `exponent` |
| `PY_MATH.SIN(value)` | Sine of an angle in radians |
| `PY_NUMPY.LINSPACE(start; stop; num)` | Creates `num` evenly spaced values and returns a vertical column |

Calc function names follow their Python module and function names, with a
`PY_` prefix (for example, `numpy.linspace` becomes `PY_NUMPY.LINSPACE`).

To display all results without selecting the entire range:

1. Install the extension and restart LibreOffice.
2. Select a single cell and enter `=PY_NUMPY.LINSPACE(1;5;5)`.
3. While editing the formula, press **Ctrl+Shift+Enter** instead of Enter.

Calc determines the result size and creates a vertical array starting at that
cell. The result area must be available. The array size is fixed when the
formula is entered: if `num` changes, select and delete the entire array, then
enter the formula again with **Ctrl+Shift+Enter**. Entering the formula normally
with Enter displays only the first value. `num` must be a positive integer.

The function uses NumPy when available in LibreOffice's Python environment;
otherwise it calculates the sequence using Python's standard library.

## Build

Build with Python 3 and the LibreOffice SDK matching the installed LibreOffice:

```sh
python3 build.py
```

### Windows (PowerShell)

```powershell
python build.py
# Or, with Python Launcher:
py -3 .\build.py
```

For the standard 64-bit LibreOffice installation, the script usually detects
LibreOffice from `PATH`, `Program Files`, or the Windows registry. If either
location is not found automatically, set it explicitly:

```powershell
$env:LIBREOFFICE_PROGRAM_DIR = 'C:\Program Files\LibreOffice\program'
$env:LIBREOFFICE_SDK_BIN = 'C:\Program Files\LibreOffice\sdk\bin'
python .\build.py
```

In Command Prompt, use:

```bat
set LIBREOFFICE_PROGRAM_DIR=C:\Program Files\LibreOffice\program
set LIBREOFFICE_SDK_BIN=C:\Program Files\LibreOffice\sdk\bin
python build.py
```

To build with LibreOffice's embedded Python, use:

```powershell
.\build.ps1
```

By default, the script uses
`C:\Program Files\LibreOffice\program\python-core-3.13.18\bin\python.exe`
and configures the environment for the build. Override the paths if needed:

```powershell
.\build.ps1 `
  -LibreOfficeProgramDir 'C:\Program Files\LibreOffice\program' `
  -LibreOfficeSdkBin 'C:\Program Files\LibreOffice\sdk\bin' `
  -PythonExe 'C:\Program Files\LibreOffice\program\python-core-3.13.18\bin\python.exe'
```

The script uses LibreOffice's `program/types.rdb` and SDK `unoidl-write` to
generate the add-in type registry, then writes `dist/PyCalc.oxt`. If LibreOffice
is installed in a non-standard location, set `LIBREOFFICE_PROGRAM_DIR` to its
`program` directory and `LIBREOFFICE_SDK_BIN` to the SDK `bin` directory.

## Install

Install `dist/PyCalc.oxt` through **Tools → Extension Manager → Add** and restart
LibreOffice. The functions then appear in Calc's Function Wizard.

The extension uses LibreOffice's embedded Python runtime; a separate Python
installation is not needed to use it. Building requires the LibreOffice SDK.
