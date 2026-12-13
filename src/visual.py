"""Generate DOT source and SVG with Graphviz."""
import json
import subprocess
from pathlib import Path


def dot_source(graph):
    """Serialize nodes and directed edges in DOT format."""
    lines = ['digraph dependencies {', '  rankdir=LR;']
    for node, children in graph.items():
        source = json.dumps(node)
        lines.append(f'  {source};')
        for child in children:
            lines.append(f'  {source} -> {json.dumps(child)};')
    return '\n'.join(lines + ['}', ''])


def render(graph, output):
    """Write DOT alongside the SVG and invoke the Graphviz renderer."""
    path = Path(output)
    source = path.with_suffix('.dot')
    source.write_text(dot_source(graph), encoding='utf-8')
    subprocess.run(['dot', '-Tsvg', str(source), '-o', str(path)], check=True)
