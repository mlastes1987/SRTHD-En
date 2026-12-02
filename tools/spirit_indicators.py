"""Native combat status literals and fixed-width text settings."""

import struct

# The renderers draw these in their native flag order. Every entry must occupy
# the same width as the two-space placeholder in the other color layer.
LABELS = (
    ("突", "Ru"), ("　", "  "), ("狙", "Sn"), ("覚", "Wa"), ("手", "Me"),
    ("共", "Re"), ("乱", "Ja"), ("熱", "Va"), ("閃", "Fl"), ("鉄", "Ir"),
    ("集", "Fo"), ("必", "Su"), ("加", "Ac"),
)
GLYPH_WIDTH = 20.0
GLYPH_HEIGHT = 24.0
# The fractional part makes this value specific to the status-row wrappers.
PITCH = 18.03125
PITCH_BITS = struct.unpack(">I", struct.pack(">f", PITCH))[0]

PS3_DRAW = 0x6BC14
PS3_LABELS = {0x471FE0 + index * 8: pair for index, pair in enumerate(LABELS)}
PS3_CALLS = (0x107394, 0x1073EC, 0x10744C, 0x1074A4,
             0xB9810, 0xB986C, 0xB9D70, 0xB9DCC)
VITA_DRAW = 0x8101EB16
VITA_CALLS = (0x8103D3B6, 0x8103D3FC, 0x8103D8C8, 0x8103D90E,
              0x8106E512, 0x8106E556, 0x8106E5A6, 0x8106E5EA)


def patch_ps3_labels(data):
    for start, (japanese, english) in PS3_LABELS.items():
        expected = japanese.encode("utf-8") + b"\0"
        if data[start:start + len(expected)] != expected:
            raise ValueError(f"Unexpected PS3 spirit literal at {start:#x}")
        data[start:start + len(expected)] = english.encode("ascii").ljust(len(expected), b"\0")


def vita_overrides():
    return {
        hex(0x122580 + index * 4): {
            "japanese": japanese,
            "english": english,
            "reason": "Fixed-cell combat status indicator",
        }
        for index, (japanese, english) in enumerate(LABELS)
    }
