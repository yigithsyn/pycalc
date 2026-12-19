import math

import unohelper
from org.pycalc import XPyMath


class PyCalc(unohelper.Base, XPyMath):
    def __init__(self, context):
        self.context = context

    def sqrt(self, value):
        return math.sqrt(value)

    def pow(self, base, exponent):
        return math.pow(base, exponent)

    def sin(self, value):
        return math.sin(value)


def create_instance(context):
    return PyCalc(context)


g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationHelper.addImplementation(
    create_instance,
    "org.pycalc.PyCalc",
    ("com.sun.star.sheet.AddIn",),
)
