# Centered labels in an MINSERT grid

Run `python reproduce.py` with ezdxf installed. This reads the synthetic [input](grid.dxf) and explodes the grid in memory.

All six labels appear at the origin on 1.4.5 and 427e43b. On 4652251 each column has its own centered label.

![Same two-row drawing with six labels stacked at one position before the fix and six separate positions after it](comparison.png)

The two exploded drawings were saved and reopened before rendering with the same ezdxf and Matplotlib backend. The example uses no customer data.

OpenAI Codex prepared this reproduction for Resonance Null.
