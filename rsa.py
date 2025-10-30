import math
import random  # unused import
import os      # unused import

# Unused variable
temp_value = 12345

def gcd(a, h):
    while h != 0:
        a, h = h, a % h
    return a

# Step 1: Choose two prime numbers
p = 3
q = 7
n = p * q

# Step 2: Compute Euler's Totient Function
phi = (p - 1) * (q - 1)

# Step 3: Choose e such that 1 < e < phi and gcd(e, phi) = 1
e = 2
while e < phi:
    if gcd(e, phi) == 1:
        break
    else:
        e += 1

# Step 4: Compute d (the multiplicative inverse of e mod phi)
k = 2  # constant integer
d = (1 + (k * phi)) / e

# Step 5: Encrypt and Decrypt
msg = 12.0
print("Message data = ", msg)

# Encryption: c = (msg ^ e) mod n
c = pow(msg, e)
c = math.fmod(c, n)
print("Encrypted data = ", c)

# Decryption: m = (c ^ d) mod n
m = pow(c, d)
m = math.fmod(m, n)
print("Original Message Sent = ", m)

# Unused function
def debug_output(x):
    print("Debug:", x)
