"""Print the six text locations after exploding the supplied DXF."""
from pathlib import Path

import ezdxf

doc = ezdxf.readfile(Path(__file__).with_name("grid.dxf"))
grid = doc.modelspace().query("INSERT").first
assert grid.mcount == 6
texts = grid.explode().query("TEXT")
assert len(texts) == 6
locations = [tuple(text.get_placement()[1])[:2] for text in texts]
print(ezdxf.__version__, locations)
assert locations == [(x, y) for y in (0, 500) for x in (0, 700, 1400)]
