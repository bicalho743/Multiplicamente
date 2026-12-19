"""Quantas cores aparecem no miolo de uma captura (BMP de 24 ou 32 bits). Tela em branco tem 1 ou 2.
Uso: python3 cores_da_tela.py tela.bmp"""
import struct
import sys
from collections import Counter

b = open(sys.argv[1], "rb").read()
ini, larg, alt, bits = *struct.unpack_from("<I", b, 10), *struct.unpack_from("<ii", b, 18), struct.unpack_from("<H", b, 28)[0]
n, alt = bits // 8, abs(alt)
passo = (larg * n + 3) // 4 * 4
# Tira 12% em cima e embaixo (relógio e barra do sistema) e junta tons parecidos
c = Counter(
    tuple(v >> 4 for v in b[p : p + 3])
    for y in range(alt * 12 // 100, alt * 88 // 100, 4)
    for p in range(ini + y * passo, ini + y * passo + larg * n, n * 4)
)
total = sum(c.values())
print(sum(1 for q in c.values() if q > total * 0.001), f"maior_cor={max(c.values()) * 100 // total}%")
