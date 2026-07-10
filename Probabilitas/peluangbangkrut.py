import numpy as np

# Parameter
lambda_claims = 5       # rata-rata klaim per tahun (Poisson)
mean_severity = 10000   # rata-rata besar klaim (Eksponensial)
initial_surplus = 50000 # modal awal perusahaan
n_simulations = 100000  # jumlah simulasi Monte Carlo

# Simulasi
losses = []
for _ in range(n_simulations):
    n_claims = np.random.poisson(lambda_claims)
    claim_sizes = np.random.exponential(mean_severity, n_claims)
    total_loss = claim_sizes.sum()
    losses.append(total_loss)

losses = np.array(losses)

# Probabilitas kerugian (surplus negatif)
prob_ruin = np.mean(losses > initial_surplus)

print("Probabilitas kerugian:", prob_ruin)