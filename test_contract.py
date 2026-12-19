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
        sender.as_hex = "0xA"

        self.game = c.IonTrail()
        self.game.records = {}
        self.board = [[i, 2 + (i-3)//8, [1,2,13,14,15,16,17,18][(i-3)%8]]
                      for i in range(3,19)]
        c.source = lambda url: {"elements": [dict(number=n, period=p, group=g)
                                             for n,p,g in self.board]}

    def test_moves(self):
        self.game.play("[3,6,14,18,10]")
        self.assertEqual(json.loads(self.game.best("0xa"))["score"], 185)
        self.game.play("[7,4,12,18,10]")
        self.assertRaises(ValueError, self.game.play, "[3,6,14,18,10]")
        self.assertEqual(json.loads(self.game.best("0xa"))["wins"], 2)
        self.assertEqual(self.game.best("0xb"), "{}")

    def test_invalid(self):
        for path in [[3,3,14,18,13], [3,14,6,18,10], [3,6,14,17,9], [False]]:
            self.assertRaises(ValueError, c.evaluate, self.board, path)
        self.board.pop()
        self.assertRaises(ValueError, c.board)
