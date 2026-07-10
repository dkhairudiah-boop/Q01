
import numpy as np
import matplotlib.pyplot as plt

# Parameter
harga_awal = 100
mean_return = 0.001
volatilitas = 0.02
hari = 30
simulasi = 1000

# Simulasi Monte Carlo
hasil = np.zeros((simulasi, hari))
for i in range(simulasi):
    returns = np.random.normal(mean_return, volatilitas, hari)
    harga = [harga_awal]
    for r in returns:
        harga.append(harga[-1] * (1 + r))
    hasil[i] = harga[1:]

# Visualisasi
plt.figure(figsize=(12,5))

# Jalur simulasi
for i in range(50):  # tampilkan 50 jalur
    plt.plot(hasil[i], alpha=0.5)
plt.title("Simulasi Monte Carlo Harga Saham")
plt.xlabel("Hari")
plt.ylabel("Harga")
plt.show()

# Histogram harga akhir
plt.hist(hasil[:,-1], bins=30, color='skyblue', alpha=0.7)
plt.title("Distribusi Harga Akhir (Monte Carlo)")
plt.xlabel("Harga Akhir")
plt.ylabel("Frekuensi")
plt.show()