#!/usr/bin/env python3
import struct, zlib, math

def png(w, h, pixels):
    def chunk(tag, data):
        c = zlib.crc32(tag + data) & 0xffffffff
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', c)
    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
    raw = b''
    for row in pixels:
        raw += b'\x00'
        for r,g,b in row:
            raw += bytes([r,g,b])
    idat = chunk(b'IDAT', zlib.compress(raw))
    iend = chunk(b'IEND', b'')
    return sig + ihdr + idat + iend

def make_icon(size):
    pixels = []
    cx = cy = size / 2
    r = size / 2
    for y in range(size):
        row = []
        for x in range(size):
            dx = x - cx + 0.5
            dy = y - cy + 0.5
            dist = math.sqrt(dx*dx + dy*dy)
            # outside circle → transparent white bg
            if dist > r - 0.5:
                row.append((255,255,255))
                continue
            # watermelon green outer
            if dist > r * 0.72:
                row.append((30, 132, 73))
            # white rind
            elif dist > r * 0.65:
                row.append((220, 240, 210))
            else:
                # red flesh
                ang = math.atan2(dy, dx)
                # seeds
                seed = False
                for sa in [0.4, 1.2, 2.0, 2.8, -0.4, -1.2, -2.0, -2.8]:
                    da = abs((ang - sa + math.pi) % (2*math.pi) - math.pi)
                    sd = abs(dist - r * 0.38)
                    if da < 0.08 and sd < r * 0.09:
                        seed = True
                        break
                if seed:
                    row.append((30, 30, 30))
                else:
                    row.append((220, 50, 50))
        pixels.append(row)
    return png(size, size, pixels)

for size in [192, 512]:
    data = make_icon(size)
    with open(f'/home/claude/suika-pwa/icons/icon-{size}.png', 'wb') as f:
        f.write(data)
    print(f'icon-{size}.png: {len(data)} bytes')

print('Done')
