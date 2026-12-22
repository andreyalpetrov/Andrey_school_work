import struct, zlib, sys

def read_png(path):
    data = open(path, 'rb').read()
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    pos = 8
    idat = b''
    w = h = bitdepth = colortype = None
    palette = None
    while pos < len(data):
        length = struct.unpack('>I', data[pos:pos+4])[0]
        ctype = data[pos+4:pos+8]
        chunk = data[pos+8:pos+8+length]
        if ctype == b'IHDR':
            w, h, bitdepth, colortype, comp, filt, inter = struct.unpack('>IIBBBBB', chunk)
            assert inter == 0, 'interlaced not supported'
        elif ctype == b'PLTE':
            palette = [chunk[i:i+3] for i in range(0, len(chunk), 3)]
        elif ctype == b'IDAT':
            idat += chunk
        elif ctype == b'IEND':
            break
        pos += 12 + length
    raw = zlib.decompress(idat)
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[colortype]
    bpp = max(1, channels * bitdepth // 8)
    stride = (w * channels * bitdepth + 7) // 8
    rows = []
    prev = bytearray(stride)
    p = 0
    for y in range(h):
        f = raw[p]; p += 1
        line = bytearray(raw[p:p+stride]); p += stride
        if f == 1:
            for i in range(bpp, stride):
                line[i] = (line[i] + line[i-bpp]) & 255
        elif f == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 255
        elif f == 3:
            for i in range(stride):
                left = line[i-bpp] if i >= bpp else 0
                line[i] = (line[i] + ((left + prev[i]) >> 1)) & 255
        elif f == 4:
            for i in range(stride):
                a = line[i-bpp] if i >= bpp else 0
                b = prev[i]
                c = prev[i-bpp] if i >= bpp else 0
                pa = abs(b - c); pb = abs(a - c); pc = abs(a + b - 2*c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 255
        rows.append(bytes(line))
        prev = line
    # convert to RGB rows
    rgb = []
    for line in rows:
        out = bytearray()
        if colortype == 3:
            if bitdepth == 8:
                for i in range(w):
                    out += palette[line[i]]
            elif bitdepth == 4:
                for i in range(w):
                    byte = line[i // 2]
                    idx = (byte >> 4) if i % 2 == 0 else (byte & 15)
                    out += palette[idx]
            elif bitdepth == 1:
                for i in range(w):
                    byte = line[i // 8]
                    idx = (byte >> (7 - i % 8)) & 1
                    out += palette[idx]
        elif colortype == 0:
            step = bitdepth // 8
            for i in range(w):
                v = line[i*step]
                out += bytes([v, v, v])
        elif colortype == 2:
            out += line[:w*3]
        elif colortype == 6:
            for i in range(w):
                out += line[i*4:i*4+3]
        elif colortype == 4:
            for i in range(w):
                g = line[i*2]
                out += bytes([g, g, g])
        rgb.append(bytes(out))
    return w, h, rgb

def write_png(path, w, h, rgb):
    def chunk(ctype, data):
        c = ctype + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)
    raw = b''.join(b'\x00' + row for row in rgb)
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)))
        f.write(chunk(b'IDAT', zlib.compress(raw, 9)))
        f.write(chunk(b'IEND', b''))

def crop_scale(rgb, w, h, x0, y0, x1, y1, scale):
    x0 = max(0, x0); y0 = max(0, y0); x1 = min(w, x1); y1 = min(h, y1)
    out = []
    for y in range(y0, y1):
        row = rgb[y][x0*3:x1*3]
        big = bytearray()
        for x in range(x1 - x0):
            pix = row[x*3:x*3+3]
            big += pix * scale
        for _ in range(scale):
            out.append(bytes(big))
    return x1 - x0, y1 - y0, out

if __name__ == '__main__':
    w, h, rgb = read_png(sys.argv[1])
    print('size:', w, h)
