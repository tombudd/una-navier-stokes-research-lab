"""Unit tests for the 3D Taylor-Green Vortex solver & cascade verifier."""

import unittest

from navier_stokes_taylor_green import (
    run_taylor_green_suite,
    simulate_taylor_green_cascade_rk4,
    verify_taylor_green_invariants,
)


class TestTaylorGreenVortex(unittest.TestCase):
    def test_01_taylor_green_3d_exact_invariants(self):
        inv = verify_taylor_green_invariants(grid_n=8)
        self.assertTrue(inv["verified"])
        self.assertLess(inv["E0_error"], 1e-12)
        self.assertLess(inv["Omega0_error"], 1e-12)
        self.assertLess(inv["max_divergence_residual"], 1e-9)

    def test_02_inviscid_energy_conservation_and_viscous_enstrophy_peak(self):
        report = run_taylor_green_suite()
        self.assertLess(report["inviscid_cascade_energy_conservation"]["energy_drift"], 1e-8)
        visc = report["viscous_cascade_enstrophy_peak"]
        self.assertTrue(visc["leray_hopf_energy_monotone"])
        self.assertTrue(visc["vortex_stretching_amplified_enstrophy"])
        self.assertGreater(visc["enstrophy_amplification_ratio"], 2.0)

    def test_03_fail_closed_guards(self):
        with self.assertRaises(ValueError):
            verify_taylor_green_invariants(grid_n=2)
        with self.assertRaises(ValueError):
            simulate_taylor_green_cascade_rk4(nu=-0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
