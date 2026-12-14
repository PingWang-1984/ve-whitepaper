# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""VE 4.3.2 的有限依赖图预检。边从断言指向它依赖的节点。"""
from collections import defaultdict, deque


def inspect_graph(edges, external=()):
    """external 是已单独核验、无下游依赖的外部锚点 ID。

    返回可复核的闭环与外部支点。调用端须确认依赖图完整，
    未标注依赖关系不能据此推断没有循环。
    """
    out = defaultdict(set)
    rev = defaultdict(set)
    nodes = set()
    for a, b in edges:
        out[a].add(b)
        rev[b].add(a)
        nodes.update((a, b))
    # 外部支点只能是独立终点。X→Y→Z→A 不会被当作独立的 X。
    valid = {x for x in external if x in nodes and not out[x]}
    witness = {x: x for x in valid}
    q = deque(sorted(valid))
    while q:
        x = q.popleft()
        for p in sorted(rev[x]):
            if p not in witness:
                witness[p] = witness[x]
                q.append(p)
    # 迭代版 Kosaraju，避免深层依赖耗尽 Python 调用栈。
    seen, order = set(), []
    for start in sorted(nodes):
        stack = [(start, False)]
        while stack:
            x, finish = stack.pop()
            if finish:
                order.append(x)
            elif x not in seen:
                seen.add(x)
                stack.append((x, True))
                stack.extend((y, False) for y in sorted(out[x], reverse=True))
    groups = []
    while order:
        x = order.pop()
        if x not in seen:
            continue
        component = set()
        todo = [x]
        while todo:
            y = todo.pop()
            if y in seen:
                seen.remove(y)
                component.add(y)
                todo.extend(rev[y])
        if len(component) > 1 or x in out[x]:
            groups.append({"nodes": sorted(component), "support": witness.get(x)})
    return {"cycles": groups, "blocked": any(not g["support"] for g in groups),
            "ignored": sorted(set(external) - valid)}
