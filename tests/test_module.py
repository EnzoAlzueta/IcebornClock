import ctypes as c
import datetime
import os
import re
from pathlib import Path
import unittest

ABI = 0x00010000
H24 = 0x1
Sample = c.CFUNCTYPE(c.c_uint32, c.c_uint32, c.c_char_p, c.c_uint32)


class Module(c.Structure):
    _fields_ = [
        ("size", c.c_uint32), ("abi", c.c_uint32), ("period_ms", c.c_uint32),
        ("sample", Sample),
    ]


class ClockModuleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dll = os.environ.get("ICEBORN_CLOCK_TEST_DLL", "build/module.dll")
        cls.dll = c.CDLL(str(Path(__file__).resolve().parents[1] / dll))
        cls.query = cls.dll.IcebornQueryClockModule
        cls.query.argtypes = [c.c_uint32]
        cls.query.restype = c.POINTER(Module)

    def module(self):
        api = self.query(ABI)
        self.assertTrue(api)
        return api.contents

    def text(self, flags, capacity=16):
        buffer = c.create_string_buffer(capacity)
        length = self.module().sample(flags, buffer, capacity)
        return length, buffer.value.decode("ascii")

    def test_contract(self):
        self.assertFalse(self.query(ABI + 1))
        api = self.module()
        self.assertEqual((api.size, api.abi, api.period_ms), (c.sizeof(Module), ABI, 1000))

    def test_24_hour_matches_windows_time(self):
        for _ in range(3):  # Retry across a minute boundary.
            before = datetime.datetime.now()
            length, text = self.text(H24)
            after = datetime.datetime.now()
            self.assertRegex(text, r"^\d{2}:\d{2}$")
            self.assertEqual(length, len(text))
            if before.minute == after.minute:
                self.assertEqual(text, before.strftime("%H:%M"))
                return
        self.fail("clock kept crossing minute boundaries")

    def test_12_hour_format(self):
        length, text = self.text(0)
        self.assertRegex(text, r"^(1[0-2]|[1-9]):[0-5]\d (AM|PM)$")
        self.assertEqual(length, len(text))

    def test_small_buffer_is_rejected(self):
        self.assertEqual(self.text(0, 4), (0, ""))
        self.assertEqual(self.text(H24, 1), (0, ""))


if __name__ == "__main__":
    unittest.main()
