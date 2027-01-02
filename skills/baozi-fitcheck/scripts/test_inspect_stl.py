"""Self-contained deterministic tests; no network or external samples."""
import struct
import unittest
from inspect_stl import inspect, check

ASCII=b"""solid sample
facet normal 0 0 1
outer loop
vertex 0 0 0
vertex 2 0 0
vertex 0 2 1
endloop
endfacet
endsolid sample
"""
BINARY=b"test".ljust(80,b"\x00")+struct.pack("<I",1)+struct.pack("<12fH",0,0,1,0,0,0,2,0,0,0,2,1,0)
class FitCheckTest(unittest.TestCase):
    def test_both_formats(self):
        for data in [ASCII,BINARY]:
            r=inspect(data)
            self.assertEqual(r["raw_extent_xyz"],[2.,2.,1.])
            self.assertEqual(r["triangles"],1)
    def test_unit_must_be_confirmed(self):
        self.assertEqual(check(inspect(ASCII),None,[50.8,50.8,25.4],0.1)["verdict"],"Unit not confirmed")
    def test_confirmed_match_and_mismatch(self):
        r=inspect(ASCII)
        self.assertEqual(check(r,"in",[50.8,50.8,25.4],0.1)["verdict"],"Within tolerance")
        self.assertEqual(check(r,"mm",[50.8,50.8,25.4],0.1)["verdict"],"Dimension mismatch")
    def test_malformed(self):
        for data in [b"bad",BINARY[:-1],ASCII.replace(b"vertex 0 2 1",b"vertex bad")]:
            with self.assertRaises(ValueError):inspect(data)
if __name__=="__main__":unittest.main()
