"""Iterative graph traversal and test repository support."""
import json
import re
from pathlib import Path


def test_index(path):
    """Load a JSON adjacency list with uppercase package names."""
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('expected a JSON object')
    for name, children in data.items():
        if not isinstance(children, list):
            raise ValueError('dependencies must be lists')
        for item in [name, *children]:
            if not isinstance(item, str) or not re.fullmatch('[A-Z]+', item):
                raise ValueError('expected uppercase Latin package names')
    return data


def traverse(index, root, excluded=''):
    """Build the reachable subgraph with an explicit DFS stack."""
    if root not in index:
        raise ValueError(f'unknown package: {root}')
    if excluded and excluded in root:
        raise ValueError('root matches filter')
    graph = {}
    stack = [root]
    while stack:
        node = stack.pop()
        if node in graph:
            continue
        children = [child for child in index.get(node, [])
                    if not excluded or excluded not in child]
        graph[node] = list(dict.fromkeys(children))
        stack.extend(reversed(graph[node]))
    return graph


def reverse_index(index):
    """Reverse every edge, including edges to missing index entries."""
    result = {name: [] for name in index}
    for parent, children in index.items():
        for child in children:
            result.setdefault(child, []).append(parent)
    return result


def reverse_dependencies(index, root, excluded=''):
    """Return all transitive dependents excluding the root itself."""
    return [name for name in traverse(reverse_index(index), root, excluded)
            if name != root]
