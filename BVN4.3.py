p, q, e = 17, 23, 5
n, phi = p * q, (p - 1) * (q - 1)
d = pow(e, -1, phi)

ten = "TranNgocPhuongNghi"

mahoa = [pow(ord(ch), e, n) for ch in ten]
giaima  = ''.join(chr(pow(c, d, n)) for c in mahoa)

print("Ma hoa :", mahoa)
print("Giai ma:", giaima)
