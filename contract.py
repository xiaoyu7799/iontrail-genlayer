# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json


def require(ok, reason):
    if not ok:
        raise gl.UserError(reason)


def source(url):
    response = gl.nondet.web.get(url)
    require(response.status == 200, "source unavailable")
    return json.loads(response.body.decode("utf-8"))


URL = "https://raw.githubusercontent.com/Bowserinator/Periodic-Table-JSON/master/PeriodicTableJSON.json"


def board():
    rows = source(URL)["elements"]
    cells = sorted([r["number"], r["period"], r["group"]] for r in rows
                   if 3 <= r["number"] <= 18)
    require([c[0] for c in cells] == list(range(3, 19)), "incomplete board")
    require(len({(p, g) for _, p, g in cells}) == 16, "duplicate tile")
    return json.dumps(cells)


def evaluate(cells, path):
    require(type(path) is list and len(path) == 5 and
            all(type(x) is int and 3 <= x <= 18 for x in path)
            and len(set(path)) == 5, "choose five distinct tiles")
    require(sum(path) == 51, "target is 51")
    score = 0
    for i, (a, b) in enumerate(zip(path, path[1:])):
        x, y = cells[a-3], cells[b-3]
        require(x[1+i%2] == y[1+i%2], "alternate period and group")
        score += (x[2] - y[2]) ** 2
    return score


class IonTrail(gl.Contract):
    records: TreeMap[str, str]

    def __init__(self):
        pass

    @gl.public.write
    def play(self, moves: str) -> None:
        require(len(moves) <= 40, "oversized")
        path = json.loads(moves)
        cells = json.loads(gl.eq_principle.strict_eq(board))
        score = evaluate(cells, path)
        key = gl.message.sender_address.as_hex.lower()
        old = json.loads(self.records.get(key, '{}'))
        require(score > old.get("score", -1), "personal best unchanged")
        self.records[key] = json.dumps(dict(path=path, score=score, board=cells,
                                            wins=old.get("wins", 0)+1))

    @gl.public.view
    def best(self, player: str) -> str:
        return self.records.get(player.lower(), '{}')
