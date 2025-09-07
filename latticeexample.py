import numpy as np

# -----------------------------
# Step 1: Define a 2D lattice
# -----------------------------
# Lattice basis vectors (columns)
B = np.array([[2, 1],
              [1, 2]])

print("Lattice basis B:")
print(B)

# Generate lattice points: integer combinations of basis vectors
def lattice_point(a, b):
    return a * B[:,0] + b * B[:,1]

print("\nExample lattice points:")
for a in range(3):
    for b in range(3):
        print(f"a={a}, b={b} -> {lattice_point(a,b)}")

# -----------------------------
# Step 2: Add small "noise" (encryption)
# -----------------------------
secret_point = lattice_point(3, 2)  # some lattice point as secret
noise = np.random.randint(-1, 2, size=2)  # small noise vector

ciphertext = secret_point + noise

print("\nSecret lattice point:", secret_point)
print("Noise added:", noise)
print("Ciphertext (secret + noise):", ciphertext)

# -----------------------------
# Step 3: Receiver tries to decode
# -----------------------------
# Simple decoding: find the closest lattice point (nearest-plane method)
def closest_lattice_point(y):
    # Solve B * x ≈ y for integer x
    x = np.linalg.solve(B, y)
    x_rounded = np.round(x).astype(int)
    return lattice_point(x_rounded[0], x_rounded[1])

decoded_point = closest_lattice_point(ciphertext)
print("\nDecoded lattice point:", decoded_point)
