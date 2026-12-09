import cramjam

payload = b"Buildroot python-cramjam runtime test\n"
compressed = cramjam.snappy.compress(payload)
decompressed = cramjam.snappy.decompress(compressed)

assert bytes(decompressed) == payload
