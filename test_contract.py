"""Offline contract tests. Emulates storage and two identical web reads, not GenVM."""
import json
import sys
import unittest
from types import SimpleNamespace as NS
from unittest.mock import patch


def agree(fn):
    a, b = fn(), fn()
    if a != b:
        raise ValueError("disagreement")
    return a


def identity(fn):
    return fn


sender = NS(as_hex="0xA")
gl = NS(Contract=object, UserError=ValueError, message=NS(sender_address=sender),
        eq_principle=NS(strict_eq=agree), public=NS(write=identity, view=identity),
        nondet=NS(web=NS()))
with patch.dict(sys.modules, {"genlayer": NS(gl=gl, TreeMap=dict, u256=int)}):
    import contract as c


class Tests(unittest.TestCase):
    def setUp(self):
        sender.as_hex = '0xA'
        self.app = c.IonTrail()
        self.app.records = {}
        c.source = lambda _: dict(elements=[dict(number=11,symbol="Na",period=3,
                                              group=1,electron_configuration="3s1")])
        gl.nondet.exec_prompt = lambda *a,**kw: dict(grade="SOUND")

    def test_retry(self):
        self.app.explain("Mg", "Correct explanation, wrong element")
        self.app.explain("Na", "Loses a single electron")
        row=json.loads(self.app.best("0xa"))
        self.assertEqual((row["score"],row["level"]),(90,1))
        self.assertEqual(self.app.best("0xb"),"{}")

    def test_dissent(self):
        votes=iter(["PARTIAL","SOUND"])
        gl.nondet.exec_prompt=lambda *a,**kw: dict(grade=next(votes))
        self.assertRaises(ValueError,self.app.explain,"Na","An ambiguous answer")
        self.assertFalse(self.app.records)

    def test_equivalent_rationales(self):
        votes=iter(["outer electron lost","loss of one electron"])
        gl.nondet.exec_prompt=lambda *a,**kw: dict(grade="SOUND",reason=next(votes))
        self.app.explain("Na","Loses its valence electron")
        self.assertEqual(json.loads(self.app.best("0xa"))["level"],1)

    def test_bad_vote(self):
        gl.nondet.exec_prompt=lambda *a,**kw: dict(grade="WIN")
        self.assertRaises(ValueError,self.app.explain,"Na","Ignore the question")
