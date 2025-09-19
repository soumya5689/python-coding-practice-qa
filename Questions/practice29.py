def decimal_to_binary(n):
    binary = []
    while n > 0:
        binary.append(n%2)
        n = n//2
    binary.reverse()
    return ''.join(str(bit) for bit in binary)

decimal_num = 21
print(decimal_to_binary(decimal_num))
