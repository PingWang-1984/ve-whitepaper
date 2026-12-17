"""VE 1.1.2 §7.6. One reading, one domain and one evidence path per decision.

Review records are inputs from a scoped adapter or reviewer. The engine checks
their shape and applicability. It cannot authenticate the reviewer's assertions.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import date
from typing import Mapping
from sources import stamp

VERSION = "0.4.1"
RULES = "1.1.2"
PENDING = "存在检验未完成"
SUSPENDED = "悬置型不可判定"
NOT_ENTERED = "未进入判定通道"
UNANCHORED = "锚定失败型不可判定"


@dataclass(frozen=True)
class Target:
    subject: str
    relation: str
    scope: str
    start: date
    end: date
    realm: str = "实体界"

    def __post_init__(self):
        if (self.realm not in {"实体界", "象征界", "观测界"} or
                not all(s.strip() for s in (self.subject, self.relation, self.scope))
                or self.end < self.start):
            raise ValueError("Invalid target, relation, domain or time window")


@dataclass(frozen=True)
class Record:
    target: Target
    source: str
    locator: str
    method: str
    basis: str
    limitations: str
    trace: tuple[str, ...]
    observed: str | None = None
    origin: str | None = None
    # A scoped exclusion needs an affirmative coverage review and its rationale.
    coverage: str = ""
    sufficient: bool | None = None

    def usable(self, target):
        fields = (self.source, self.locator, self.method, self.basis, self.limitations)
        return (self.target == target and all(isinstance(s, str) and s.strip() for s in fields)
                and isinstance(self.trace, tuple) and bool(self.trace)
                and all(isinstance(s, str) and s.strip() for s in self.trace))


def lineage(origins):
    """Group known upstream identifiers. Different origins do not prove independence."""
    groups, unknown = {}, []
    for index, origin in enumerate(origins):
        if origin and origin.strip():
            groups.setdefault(origin.strip(), []).append(index)
        else:
            unknown.append(index)
    return dict(groups=groups, unknown=unknown, independence="UNKNOWN")


def precheck(root, dependencies: Mapping[str, tuple[str, ...]],
             anchors: Mapping[str, bool | None]):
    """A.4. Only reachable cycles matter. An external anchor is reviewed per node.

    True = valid external route, False = verified absent, missing/None = unreviewed.
    Removing anchored nodes leaves exactly those cycles that bypass all anchors.
    """
    reachable = set()
    todo = [root]
    while todo:
        node = todo.pop()
        if node not in reachable:
            reachable.add(node)
            todo.extend(dependencies.get(node, ()))

    def cycle(nodes):
        # Iterative DFS retains a witness for each failure without recursion limits.
        done = set()
        for first in sorted(nodes):
            if first in done:
                continue
            stack = [(first, iter(dependencies.get(first, ())))]
            active = {first: 0}
            while stack:
                node, edges = stack[-1]
                nxt = next(edges, None)
                if nxt is None:
                    done.add(node)
                    active.pop(node)
                    stack.pop()
                elif nxt in active:
                    return [s for s, _ in stack[active[nxt]:]] + [nxt]
                elif nxt in nodes and nxt not in done:
                    active[nxt] = len(stack)
                    stack.append((nxt, iter(dependencies.get(nxt, ()))))
        return []

    invalid = cycle({n for n in reachable if anchors.get(n) is False})
    if invalid:
        return {"state": "逻辑无效", "cycle": invalid}
    pending = cycle({n for n in reachable if anchors.get(n) is not True})
    if pending:
        return {"state": "待复核", "cycle": pending}
    return {"state": "通过", "cycle": cycle(reachable)}


def describe(target):
    return dict(subject=target.subject, relation=target.relation, scope=target.scope,
                realm=target.realm, t_exist=[target.start.isoformat(), target.end.isoformat()])


def decide(target, *, anchored: bool | None, existence: bool | None = None,
           record: Record | None = None, witnessed: bool | None = None,
           chain: tuple[str, ...] | None = None, dependencies=None, anchors=None,
           participant=False):
    """Evaluate the required fact of one scoped atom. None = unknown, () = verified no chain."""
    check = precheck("claim", dependencies or {}, anchors or {})
    evidence = None
    if record:
        evidence = {**asdict(record), "target": describe(record.target)}

    def result(state, reason, final=False):
        return dict(**describe(target), version=VERSION, rules=RULES, state=state,
                    verdict=state if final else None, reason_code=reason,
                    t_observe=record.observed if record else None, t_judge=stamp(),
                    precheck=check, record=evidence, anchored=anchored,
                    existence=existence, witnessed=witnessed, chain=chain)

    if target.realm == "观测界" and participant is not True:
        return result("无权判定", "EXPERIENCER_ONLY")
    if check["state"] != "通过":
        return result(check["state"], "PURE_CYCLE" if check["state"] == "逻辑无效"
                      else "EXTERNAL_ANCHOR_UNCHECKED")
    if anchored is False:
        return result(UNANCHORED, "NO_REFERENT", True)
    if anchored is not True:
        return result("锚定待核查", "ANCHOR_UNCHECKED")
    if existence is not True and existence is not False:
        return result(PENDING, "EXISTENCE_OPEN")
    if not record or not record.usable(target):
        return result(PENDING, "MISSING_OR_MISMATCHED_BASIS")
    if existence is False:
        if witnessed is True:
            return result("待复核", "INCONSISTENT_PATH")
        if (record.sufficient is not True or not isinstance(record.coverage, str)
                or not record.coverage.strip()):
            return result(PENDING, "EXCLUSION_INCOMPLETE")
        return result("假", "SCOPED_EXCLUSION", True)
    if witnessed is True:
        if not isinstance(record.observed, str) or not record.observed.strip():
            return result("观测待核查", "WITNESS_TIME_MISSING")
        return result("真", "WITNESSED", True)
    if witnessed is not False:
        return result("观测待核查", "WITNESS_UNCHECKED")
    if not isinstance(chain, tuple) or any(not isinstance(x, str) or not x.strip() for x in chain):
        return result("推导链待核查", "CHAIN_UNCHECKED")
    if chain:
        return result(SUSPENDED, "DERIVATION_PENDING_WITNESS", True)
    return result(NOT_ENTERED, "NO_DERIVATION", True)


def predicate_on_holder(holder, *, outer_negative=False):
    """§7.3.2. Only a failed existential prerequisite settles the full statement."""
    if holder["verdict"] != "假" or holder["reason_code"] != "SCOPED_EXCLUSION":
        return None
    # Negation inside the predicate leaves the existential prerequisite intact.
    return "真" if outer_negative else "假"
