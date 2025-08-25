import struct
import sys

def read_and_unpack(file_path, fmt):
    with open(file_path, 'rb') as f:
        data = f.read(struct.calcsize(fmt))
        return struct.unpack(fmt, data)

def pack_and_print(values, fmt):
    packer = struct.Struct(fmt)
    packed = packer.pack(*values)
    print(packed)

def main():
    if len(sys.argv) != 5:
        print("Usage: python3 client.py <file1> <file2> <file3> <file4>")
        sys.exit(1)

    fmt1 = 'if?'
    result1 = read_and_unpack(sys.argv[1], fmt1)
    print(result1)

    fmt2 = '?c9s'
    result2 = read_and_unpack(sys.argv[2], fmt2)
    print(result2)

    fmt3 = '9sfi'
    result3 = read_and_unpack(sys.argv[3], fmt3)
    print(result3)

    fmt4 = '?ic'
    result4 = read_and_unpack(sys.argv[4], fmt4)
    print(result4)

    pack_and_print([70.0, 70, b'T', True, b'elso' + b'\x00' * 8], 'fic?12s')

    pack_and_print([73.5, 0, b'X'], 'f?c')

    pack_and_print([61, b'masodik' + b'\x00' * 3, 80.9], 'i10sf')

    pack_and_print([b'Z', 92, b'harmadik' + b'\x00' * 5], 'ci13s')

if __name__ == "__main__":
    main()