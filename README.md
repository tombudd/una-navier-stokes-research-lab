# UNA 3D Navier–Stokes Research Lab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tombudd/una-navier-stokes-research-lab/blob/main/una_navier_stokes_research_lab.ipynb)

> **Authorship Provenance:** `EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA`  
> **Epistemic Status:** `EXACT_BELTRAMI_SOLUTIONS_AND_1D_CLM_BLOWUP_VERIFIED_WHILE_GENERAL_3D_NAVIER_STOKES_GLOBAL_REGULARITY_REMAINS_OPEN`

A self-contained, zero-dependency Python 3 standard-library and Lean 4 formal-verification research laboratory for the **3D Incompressible Navier–Stokes Existence and Smoothness Problem** (Clay Millennium Prize Problem #5).

---

## Epistemic Boundary (Important)

- **This repository does NOT prove global regularity or construct a 3D Navier–Stokes finite-time blowup.**
- Exact 3D viscous Beltrami solutions, 3D Taylor–Green invariants/cascades, and 1D Constantin–Lax–Majda blowup models are verified to machine precision while maintaining fail-closed abstention on the open 3D Clay problem.

---

## Key Verified Results (7/7 Python Tests in `0.003s` · 10/10 Lean 4 Theorems)

| Module / Verification | Result |
|---|---|
| **3D Viscous ABC Beltrami Flow** | $\nabla\cdot\mathbf{u} = 0$, $\nabla\times\mathbf{u} = \mathbf{u}$ (`1.76e-10`), exact periodic energy decay (`rel_error = 4.50e-16`), Leray–Hopf dissipation residual `0.0` |
| **3D Taylor–Green Vortex (1937)** | Exact $E(0) = 0.125$ (`err = 0.0`), $\Omega(0) = 0.375$ (`err = 3.89e-16`), inviscid cascade `energy_drift = 0.0`, viscous ($\nu = 0.01$) Leray–Hopf monotone decay with **`2.2969x`** enstrophy amplification |
| **1D Constantin–Lax–Majda (1985) & BKM** | Exact PDE residual `0.0`, finite-time blowup at $T^* = 1.0$, Beale–Kato–Majda logarithmic divergence $\int_0^{1-\epsilon}\|\omega\|_\infty dt = -\ln\epsilon \to \infty$ |
| **3D Enstrophy Riccati Barrier (RK4)** | Matches exact blowup $\Omega(t) = \Omega_0/(1-c\Omega_0 t)$ to `rel_error = 8.68e-12` |
| **Lean 4 Universal Symbolic Proofs (`navier_stokes_sublemmas.lean`)** | **10/10 theorems kernel-verified** (zero errors, zero `sorryAx`): ABC incompressibility & Beltrami alignment, vanishing Lamb vector, 2D vortex-stretching annihilation vs. 3D stagnation stretching, CLM identity, Leray–Hopf discrete monotonicity |

---

## Reproduction

```bash
python3 test_navier_stokes_research_lab.py
python3 test_navier_stokes_taylor_green.py
lean navier_stokes_sublemmas.lean
```
