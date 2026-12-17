decrypted = bytearray()

with open('flag.REXOR', 'rb') as f:
    data = f.read()

for byte in data:
    decrypted.append(byte ^ 0x55)

with open('decrypted', 'wb') as f:
    f.write(decrypted)
