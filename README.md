# PyCalc

PyCalc is a Python UNO Calc Add-In. The first version exposes three functions:

| Calc function | Behavior |
| --- | --- |
| `PY_MATH.SQRT(value)` | Square root of a non-negative number |
| `PY_MATH.POW(base; exponent)` | `base` raised to `exponent` |
| `PY_MATH.SIN(value)` | Sine of an angle in radians |

## Build

Build with Python 3 and the LibreOffice SDK matching the installed LibreOffice:

```sh
python3 build.py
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
