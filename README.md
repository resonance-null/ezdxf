# Moving a column with a two-line attribute

Run `python reproduce.py` with ezdxf installed. The script opens the [synthetic R2018 drawing](column.dxf), moves the block by 500 units, saves a temporary file and opens it again.

With 1.4.5 and 6f2f276 the column moves, but the label stays at zero. With 68c6375 the label moves with the column.

![Left, the label stays behind. Right, the same label is inside the moved column.](comparison.png)

Both views use the same ezdxf drawing backend and scale. The drawing contains no customer data.

OpenAI Codex prepared and tested this example for Resonance Null.
