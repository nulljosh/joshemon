"""Fill an icon's see-through corners with its own background, since the App Store refuses an icon with any transparency. Usage: flaticon.py in.png out.png"""
import struct
import sys
import zlib

png = open(sys.argv[1], 'rb').read()
at, data = 8, b''
while at < len(png):
    size, kind = struct.unpack('>I4s', png[at:at + 8])
    body = png[at + 8:at + 8 + size]
    if kind == b'IHDR':
        w, h, depth, colour, _, _, interlace = struct.unpack('>IIBBBBB', body)
        if (depth, colour, interlace) != (8, 6, 0):
            sys.exit('flaticon.py: needs a plain 8-bit RGBA png')
    elif kind == b'IDAT':
        data += body
    at += size + 12

data = zlib.decompress(data)
stride = w * 4
rows, above = [], bytearray(stride)
for y in range(h):
    start = y * (stride + 1)
    how, row = data[start], bytearray(data[start + 1:start + 1 + stride])
    for i in range(stride):
        a = row[i - 4] if i >= 4 else 0
        b = above[i]
        c = above[i - 4] if i >= 4 else 0
        if how == 1:
            add = a
        elif how == 2:
            add = b
        elif how == 3:
            add = (a + b) // 2
        elif how == 4:
            pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
            add = a if pa <= pb and pa <= pc else b if pb <= pc else c
        else:
            add = 0
        row[i] = (row[i] + add) & 255
    rows.append(row)
    above = row

back = rows[0][w // 2 * 4:w // 2 * 4 + 3]  # the middle of the top edge is plain background
out = bytearray()
for row in rows:
    out.append(0)
    for x in range(0, stride, 4):
        alpha = row[x + 3]
        for i in range(3):
            out.append((row[x + i] * alpha + back[i] * (255 - alpha)) // 255)


def chunk(kind, body):
    return struct.pack('>I', len(body)) + kind + body + struct.pack('>I', zlib.crc32(kind + body))


with open(sys.argv[2], 'wb') as f:
    f.write(png[:8] + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(bytes(out), 9)) + chunk(b'IEND', b''))
