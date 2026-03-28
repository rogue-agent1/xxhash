#!/usr/bin/env python3
"""xxhash - xxHash 32-bit implementation."""
import argparse, struct, sys

PRIME1, PRIME2, PRIME3, PRIME4, PRIME5 = 0x9E3779B1, 0x85EBCA77, 0xC2B2AE3D, 0x27D4EB2F, 0x165667B1
M32 = 0xFFFFFFFF
def rotl32(x, r): return ((x << r) | (x >> (32 - r))) & M32

def xxh32(data: bytes, seed: int = 0) -> int:
    length = len(data)
    idx = 0
    if length >= 16:
        v1 = (seed + PRIME1 + PRIME2) & M32
        v2 = (seed + PRIME2) & M32
        v3 = seed & M32
        v4 = (seed - PRIME1) & M32
        while idx <= length - 16:
            for v_ref in [0, 1, 2, 3]:
                k = struct.unpack_from("<I", data, idx)[0]; idx += 4
                if v_ref == 0: v1 = (rotl32((v1 + k * PRIME2) & M32, 13) * PRIME1) & M32
                elif v_ref == 1: v2 = (rotl32((v2 + k * PRIME2) & M32, 13) * PRIME1) & M32
                elif v_ref == 2: v3 = (rotl32((v3 + k * PRIME2) & M32, 13) * PRIME1) & M32
                else: v4 = (rotl32((v4 + k * PRIME2) & M32, 13) * PRIME1) & M32
        h = (rotl32(v1, 1) + rotl32(v2, 7) + rotl32(v3, 12) + rotl32(v4, 18)) & M32
    else:
        h = (seed + PRIME5) & M32
    h = (h + length) & M32
    while idx <= length - 4:
        k = struct.unpack_from("<I", data, idx)[0]; idx += 4
        h = (rotl32((h + k * PRIME3) & M32, 17) * PRIME4) & M32
    while idx < length:
        h = (rotl32((h + data[idx] * PRIME5) & M32, 11) * PRIME1) & M32; idx += 1
    h ^= h >> 15; h = (h * PRIME2) & M32; h ^= h >> 13; h = (h * PRIME3) & M32; h ^= h >> 16
    return h

def main():
    p = argparse.ArgumentParser(description="xxHash 32-bit")
    p.add_argument("input", nargs="?")
    p.add_argument("-s", "--string")
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()
    if args.string: data = args.string.encode()
    elif args.input: data = open(args.input, "rb").read()
    else: data = sys.stdin.buffer.read()
    print(f"0x{xxh32(data, args.seed):08X}")

if __name__ == "__main__":
    main()
