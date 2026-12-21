import builtins
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch


def load_addin():
    unohelper = types.ModuleType("unohelper")
    unohelper.Base = type("Base", (), {})
    unohelper.ImplementationHelper = lambda: types.SimpleNamespace(
        addImplementation=lambda *args: None
    )
    org = types.ModuleType("org")
    pycalc = types.ModuleType("org.pycalc")
    pycalc.XPyMath = type("XPyMath", (), {})
    spec = importlib.util.spec_from_file_location(
        "pycalc_addin", Path(__file__).resolve().parents[1] / "PyCalc.py"
    )
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, {"unohelper": unohelper, "org": org, "org.pycalc": pycalc}):
        spec.loader.exec_module(module)
    return module.PyCalc(None)


class LinspaceTests(unittest.TestCase):
    def test_vertical_result_without_numpy(self):
        addin = load_addin()
        original_import = builtins.__import__

        def without_numpy(name, *args, **kwargs):
            if name == "numpy":
                raise ModuleNotFoundError("No module named numpy")
            return original_import(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=without_numpy):
            self.assertEqual(
                addin.linspace(1, 5, 5), ((1.0,), (2.0,), (3.0,), (4.0,), (5.0,))
            )
            self.assertEqual(addin.linspace(1, 5, 1), ((1.0,),))
            with self.assertRaises(ValueError):
                addin.linspace(1, 5, 0)

    def test_numpy_result_is_converted_to_vertical_tuples(self):
        addin = load_addin()
        numpy = types.SimpleNamespace(linspace=lambda start, stop, num: [start, stop])
        with patch.dict(sys.modules, {"numpy": numpy}):
            self.assertEqual(addin.linspace(1, 5, 2), ((1.0,), (5.0,)))


if __name__ == "__main__":
    unittest.main()
