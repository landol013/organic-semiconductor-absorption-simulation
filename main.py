import numpy as np
import matplotlib.pyplot as plt

def gaussian_absorption(energy, excitation_energy, oscillator_strength, sigma=0.12):
    return oscillator_strength * np.exp(
        -((energy - excitation_energy) ** 2) / (2 * sigma ** 2)
    )

energy = np.linspace(1.0, 3.5, 1000)

materials = {
    "Molecule A": {"excitation_energy": 2.35, "oscillator_strength": 1.0},
    "Molecule B": {"excitation_energy": 2.10, "oscillator_strength": 1.2},
    "Molecule C": {"excitation_energy": 1.85, "oscillator_strength": 1.4},
}

plt.figure(figsize=(8, 5))

for name, params in materials.items():
    absorption = gaussian_absorption(
        energy,
        params["excitation_energy"],
        params["oscillator_strength"]
    )
    plt.plot(energy, absorption, label=name)

plt.xlabel("Photon Energy (eV)")
plt.ylabel("Absorption Intensity (a.u.)")
plt.title("Simulated Optical Absorption Spectra")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("absorption_spectrum.png", dpi=300)
plt.show()
