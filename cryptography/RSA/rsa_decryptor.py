def rsa_decrypt_number(p, q, e, ciphertext):
    # RSA math (cryptography layer)
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    m = pow(ciphertext, d, n)
    return m


def number_to_readable(m):
    # Representation layer
    byte_length = (m.bit_length() + 7) // 8
    raw_bytes = m.to_bytes(byte_length, byteorder="big")

    print("Plaintext integer (m):")
    print(m)
    print()

    print("Raw bytes:")
    print(raw_bytes)
    print()

    # ASCII
    try:
        print("ASCII:")
        print(raw_bytes.decode("ascii"))
    except UnicodeDecodeError:
        print("ASCII: not valid")
    print()

    # UTF-8
    try:
        print("UTF-8:")
        print(raw_bytes.decode("utf-8"))
    except UnicodeDecodeError:
        print("UTF-8: not valid")
    print()

    # Hex (always valid)
    print("Hex:")
    print(raw_bytes.hex())


p = int(input("Input 1st prime:"))
q = int(input("Input the 2nd prime:"))
e = int(input("Input the exponent:"))
ciphertext = int(input("Input the cipher-text:"))

m = rsa_decrypt_number(p, q, e, ciphertext)
number_to_readable(m)