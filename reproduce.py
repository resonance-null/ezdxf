"""Move a block 500 drawing units and check both text positions after reopening."""

from pathlib import Path
from tempfile import TemporaryDirectory
import ezdxf


def move_column(output):
    drawing = ezdxf.readfile(Path(__file__).with_name("column.dxf"))
    drawing.modelspace().query("INSERT").first.translate(500, 0, 0)
    drawing.saveas(output)
    result = ezdxf.readfile(output)
    block = result.modelspace().query("INSERT").first
    mark = block.get_attrib("MARK")
    text = mark.virtual_mtext_entity()
    print(
        ezdxf.__version__,
        "INSERT",
        block.dxf.insert,
        "ATTRIB",
        mark.dxf.insert,
        "MTEXT",
        text.dxf.insert,
    )
    assert text.plain_text() == "C1\nL2"
    assert block.dxf.insert == mark.dxf.insert == (500, 0, 0)
    assert text.dxf.insert == block.dxf.insert


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        move_column(Path(tmp) / "moved.dxf")
