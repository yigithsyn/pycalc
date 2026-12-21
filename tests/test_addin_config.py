import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


class AddInConfigTests(unittest.TestCase):
    def test_linspace_registration(self):
        root = ET.parse(Path(__file__).resolve().parents[1] / "CalcAddIn.xcu").getroot()
        name = "{http://openoffice.org/2001/registry}name"
        functions = root.find(
            "./node[@oor:name='AddInInfo']"
            "/node[@oor:name='org.pycalc.PyCalc']"
            "/node[@oor:name='AddInFunctions']",
            {"oor": "http://openoffice.org/2001/registry"},
        )
        self.assertIsNotNone(functions)
        linspace = next(
            (node for node in functions if node.get(name) == "linspace"), None
        )
        self.assertIsNotNone(linspace)
        properties = {
            prop.get(name): prop.findtext("value") for prop in linspace.findall("prop")
        }
        self.assertEqual(properties["DisplayName"], "PY_NUMPY.LINSPACE")
        self.assertEqual(properties["CompatibilityName"], "PY_NUMPY.LINSPACE")


if __name__ == "__main__":
    unittest.main()
