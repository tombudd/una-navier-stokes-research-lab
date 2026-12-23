"""Unit tests for the UNA 3D Navier-Stokes Research Lab (V0.1)."""

import unittest

from navier_stokes_research_engine import (
    abc_velocity,
    clm_exact_sup_norm,
    integrate_3d_enstrophy_riccati_rk4,
    run_navier_stokes_research_suite,
    verify_abc_beltrami_navier_stokes,
    verify_clm_bkm_blowup,
)


class TestNavierStokesResearchLab(unittest.TestCase):
    def test_01_abc_beltrami_3d_divergence_curl_and_energy(self):
        res = verify_abc_beltrami_navier_stokes(A=1.0, B=0.8, C=0.6, nu=0.1, t=1.5)
        self.assertTrue(res["verified"])
        self.assertLess(res["max_divergence_residual"], 1e-9)
        self.assertLess(res["max_beltrami_curl_minus_u_error"], 1e-9)
        self.assertLess(res["energy_rel_error"], 1e-12)
        self.assertEqual(res["leray_hopf_dissipation_residual"], 0.0)

    def test_02_clm_vortex_stretching_bkm_blowup(self):
        res = verify_clm_bkm_blowup()
        self.assertEqual(res["blowup_time_T_star"], 1.0)
        self.assertTrue(res["bkm_diverges_logarithmically"])
        self.assertAlmostEqual(clm_exact_sup_norm(0.999), 1000.0, places=6)

    def test_03_3d_enstrophy_riccati_rk4(self):
        res = integrate_3d_enstrophy_riccati_rk4(omega_0=1.0, c_stretch=0.5, t_end=1.8, steps=1800)
        self.assertTrue(res["verified"])
        self.assertAlmostEqual(res["exact_enstrophy"], 10.0, places=8)
        self.assertLess(res["relative_error"], 1e-8)

    def test_04_fail_closed_guards_and_suite_contract(self):
        with self.assertRaises(ValueError):
            abc_velocity(0.0, 0.0, 0.0, -1.0, 1.0, 1.0, 1.0, 0.1)
        with self.assertRaises(ValueError):
            clm_exact_sup_norm(1.0)
        with self.assertRaises(ValueError):
            integrate_3d_enstrophy_riccati_rk4(omega_0=1.0, c_stretch=0.5, t_end=2.5)
        report = run_navier_stokes_research_suite()
        self.assertEqual(report["authorship_provenance"], "EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA")
        self.assertIn("REMAINS_OPEN", report["epistemic_abstention"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
