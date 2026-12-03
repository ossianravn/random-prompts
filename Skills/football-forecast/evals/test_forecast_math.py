"""Numerical regression/property tests; run with Python's stdlib unittest."""

import importlib.util
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "forecast_math.py"
sys.dont_write_bytecode = True
SPEC = importlib.util.spec_from_file_location("forecast_math", SCRIPT)
fm = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fm)


class GoalTests(unittest.TestCase):
    def test_zero_rates_are_degenerate(self):
        result = fm.goals({"home_mean": 0, "away_mean": 0})
        self.assertEqual(result["one_x_two"], {"home": 0, "draw": 1, "away": 0})
        self.assertEqual(result["top_exact_scores"], [{"home_goals": 0, "away_goals": 0, "probability": 1}])
        self.assertEqual(result["clean_sheets"], {"home": 1, "away": 1})
        self.assertEqual(result["both_teams_to_score"], {"yes": 0, "no": 1})
        self.assertTrue(all(v == {"under": 1, "over": 0} for v in result["totals"].values()))
        self.assertEqual(result["numerical_mass"]["retained"], 1)

    def test_known_score_totals_and_clean_sheet_orientation(self):
        result = fm.goals({"home_mean": 1.6, "away_mean": 1.1, "top_n": 3})
        top = result["top_exact_scores"][0]
        self.assertEqual((top["home_goals"], top["away_goals"]), (1, 1))
        self.assertAlmostEqual(top["probability"], math.exp(-2.7) * 1.6 * 1.1, places=14)
        self.assertAlmostEqual(result["totals"]["2.5"]["under"], math.exp(-2.7) * (1 + 2.7 + 2.7**2 / 2))
        self.assertAlmostEqual(result["clean_sheets"]["home"], math.exp(-1.1))
        self.assertAlmostEqual(result["clean_sheets"]["away"], math.exp(-1.6))

    def test_mass_symmetry_and_score_moments(self):
        rng = random.Random(42017)
        for home, away in [(0, 3), (100, 100), (1.2, 0.8)] + [(rng.random() * 5, rng.random() * 5) for _ in range(12)]:
            with self.subTest(home=home, away=away):
                result = fm.goals({"home_mean": home, "away_mean": away})
                reverse = fm.goals({"home_mean": away, "away_mean": home})
                mass = result["numerical_mass"]
                self.assertAlmostEqual(math.fsum(result["one_x_two"].values()), mass["retained"], places=14)
                self.assertLessEqual(abs(1 - mass["retained"]), mass["tail_upper_bound"] + mass["roundoff_tolerance"])
                self.assertAlmostEqual(result["one_x_two"]["home"], reverse["one_x_two"]["away"], places=13)
                self.assertAlmostEqual(result["one_x_two"]["draw"], reverse["one_x_two"]["draw"], places=13)
                pmf, bound = fm._poisson_pmf(home)
                self.assertLessEqual(abs(1 - math.fsum(pmf)), bound + 1e-12)
                self.assertAlmostEqual(math.fsum(n * p for n, p in enumerate(pmf)), home, delta=2e-10)

    def test_scenario_mixture_is_not_a_mean_plugin(self):
        result = fm.goals({"scenarios": [
            {"probability": 0.5, "home_mean": 0, "away_mean": 0},
            {"probability": 0.5, "home_mean": 4, "away_mean": 4},
        ]})
        plugin = fm.goals({"home_mean": 2, "away_mean": 2})
        self.assertEqual(result["means"], plugin["means"])
        expected = 0.5 * (1 - math.exp(-4)) ** 2
        self.assertAlmostEqual(result["both_teams_to_score"]["yes"], expected)
        self.assertGreater(abs(expected - plugin["both_teams_to_score"]["yes"]), 0.2)
        zero_score = next(s for s in result["top_exact_scores"] if s["home_goals"] == s["away_goals"] == 0)
        self.assertAlmostEqual(zero_score["probability"], 0.5 + 0.5 * math.exp(-8))


class CountTests(unittest.TestCase):
    def test_poisson_tails_and_tiny_tail_survive_cancellation(self):
        result = fm.counts({"mean": 2, "thresholds": [0, 1, 3, 30], "quantiles": []})
        self.assertEqual(result["mean"], result["variance"])
        self.assertEqual(result["thresholds"][0]["at_least"], 1)
        self.assertEqual(result["thresholds"][0]["below"], 0)
        self.assertAlmostEqual(result["thresholds"][2]["at_least"], 1 - 5 * math.exp(-2), places=14)
        self.assertGreater(result["thresholds"][3]["at_least"], 0)
        self.assertLess(result["thresholds"][3]["at_least"], 1e-20)

    def test_zero_mean_and_absent_scenario_quantiles(self):
        for extra in ({}, {"dispersion": 0.2}):
            zero = fm.counts({"mean": 0, "thresholds": [0, 1], **extra})
            self.assertEqual([q["count"] for q in zero["predictive_quantiles"]], [0, 0, 0])
            self.assertEqual(zero["thresholds"][1]["at_least"], 0)
        mixture = fm.counts({"scenarios": [{"probability": 0.5, "mean": 0}, {"probability": 0.5, "mean": 8}],
                             "thresholds": [1], "quantiles": [0.05, 0.5, 0.95]})
        plugin = fm.counts({"mean": 4, "thresholds": [1]})
        self.assertEqual(mixture["mean"], 4)
        self.assertEqual(mixture["variance"], 20)
        self.assertEqual(mixture["predictive_quantiles"][1]["count"], 0)
        self.assertAlmostEqual(mixture["thresholds"][0]["at_least"], 0.5 * (1 - math.exp(-8)))
        self.assertGreater(plugin["thresholds"][0]["at_least"] - mixture["thresholds"][0]["at_least"], 0.4)

    def test_negative_binomial_matches_geometric_distribution(self):
        result = fm.counts({"mean": 2, "dispersion": 1, "thresholds": [0, 1, 3, 5, 50],
                            "quantiles": [0.1, 0.5, 0.9]})
        self.assertEqual(result["variance"], 6)
        self.assertEqual([q["count"] for q in result["predictive_quantiles"]], [0, 1, 5])
        for row in result["thresholds"]:
            self.assertAlmostEqual(row["at_least"], (2 / 3) ** row["threshold"], places=13)

    def test_negative_binomial_recurrence_and_mixture_variance(self):
        for mean, shape in [(0.8, 0.25), (7, 2.3), (20, 32), (100, 1000)]:
            probability = math.exp(-shape * math.log1p(mean / shape))
            cumulative = probability
            for n in range(1, 130):
                probability *= ((n - 1 + shape) / n) * (mean / (shape + mean))
                cumulative += probability
                if n in (1, 10, 30, 70, 120):
                    cdf, sf = fm._count_cdf_sf(n, mean, shape)
                    self.assertAlmostEqual(cdf, cumulative, delta=2e-11)
                    self.assertAlmostEqual(cdf + sf, 1, places=14)
        mixture = fm.counts({"scenarios": [{"probability": 0.4, "mean": 0}, {"probability": 0.6, "mean": 10}],
                             "dispersion": 2, "quantiles": []})
        self.assertEqual(mixture["mean"], 6)
        self.assertEqual(mixture["variance"], 60)

    def test_large_dispersion_tends_to_poisson_and_tiny_shape_retains_tail(self):
        for n in (0, 1, 3, 8, 20):
            expected = fm._count_cdf_sf(n, 4, None)
            for shape in (1e8, 1e100):
                actual = fm._count_cdf_sf(n, 4, shape)
                self.assertAlmostEqual(actual[0], expected[0], delta=2e-8)
                self.assertAlmostEqual(actual[1], expected[1], delta=2e-8)
        cdf, sf = fm._count_cdf_sf(3, 5, 1e-12)
        self.assertGreater(sf, 0)
        self.assertLess(sf, 1e-9)
        self.assertAlmostEqual(cdf + sf, 1, places=14)

    def test_quantiles_satisfy_discrete_definition_and_tail_monotonicity(self):
        rng = random.Random(17)
        for _ in range(20):
            mean = rng.uniform(0.01, 30)
            shape = None if rng.random() < 0.5 else rng.uniform(0.2, 20)
            request = {"mean": mean, "thresholds": list(range(20)), "quantiles": [0.05, 0.5, 0.95]}
            if shape is not None:
                request["dispersion"] = shape
            result = fm.counts(request)
            tails = [row["at_least"] for row in result["thresholds"]]
            self.assertEqual(tails, sorted(tails, reverse=True))
            for row in result["thresholds"]:
                self.assertAlmostEqual(row["below"] + row["at_least"], 1, places=13)
                self.assertAlmostEqual(row["at_most"] + row["above"], 1, places=13)
            for item in result["predictive_quantiles"]:
                self.assertGreaterEqual(fm._count_cdf_sf(item["count"], mean, shape)[0] + 1e-13, item["probability"])
                self.assertLess(fm._count_cdf_sf(item["count"] - 1, mean, shape)[0], item["probability"])


class RateAndPriceTests(unittest.TestCase):
    def test_explicit_pooling_and_zero_observed_minutes(self):
        result = fm.pool_rate({"events": 6, "minutes": 180, "prior_per90": 1, "prior_minutes": 360})
        self.assertAlmostEqual(result["pooled_per90"], 5 / 3)
        self.assertEqual(result["observed_per90"], 3)
        self.assertEqual(result["prior_expected_events"], 4)
        self.assertAlmostEqual(result["data_weight"] + result["prior_weight"], 1)
        prior = fm.pool_rate({"events": 0, "minutes": 0, "prior_per90": 1.2, "prior_minutes": 900})
        self.assertEqual(prior["pooled_per90"], 1.2)
        self.assertIsNone(prior["observed_per90"])

    def test_odds_margin_normalization_fair_prices_and_ev(self):
        result = fm.odds({"prices": {"home": 2.1, "draw": 3.5, "away": 4},
                          "probabilities": {"home": 0.5, "draw": 0.25, "away": 0.25}})
        total = 1 / 2.1 + 1 / 3.5 + 1 / 4
        self.assertAlmostEqual(result["overround"], total - 1)
        self.assertAlmostEqual(math.fsum(result["normalized_probabilities"].values()), 1)
        self.assertEqual(result["model_fair_odds"], {"home": 2, "draw": 4, "away": 4})
        self.assertAlmostEqual(result["unit_ev"]["home"], 0.05)
        self.assertAlmostEqual(result["unit_ev"]["draw"], -0.125)
        self.assertEqual(result["unit_ev"]["away"], 0)
        fair = fm.odds({"prices": result["market_fair_odds"], "probabilities": result["normalized_probabilities"]})
        for ev in fair["unit_ev"].values():
            self.assertAlmostEqual(ev, 0)
        self.assertIsNone(fm.odds({"prices": {"yes": 2, "no": 2}})["unit_ev"])
        self.assertLess(fm.odds({"prices": {"yes": 3, "no": 3}})["overround"], 0)
        zero = fm.odds({"prices": {"yes": 2, "no": 2}, "probabilities": {"yes": 0, "no": 1}})
        self.assertIsNone(zero["model_fair_odds"]["yes"])
        self.assertEqual(zero["unit_ev"]["yes"], -1)

    def test_refunds_half_wins_half_losses_and_fair_odds(self):
        states = [
            {"probability": 0.25, "win_fraction": 1, "loss_fraction": 0},
            {"probability": 0.2, "win_fraction": 0, "loss_fraction": 1},
            {"probability": 0.15, "win_fraction": 0, "loss_fraction": 0},
            {"probability": 0.2, "win_fraction": 0.5, "loss_fraction": 0},
            {"probability": 0.2, "win_fraction": 0, "loss_fraction": 0.5},
        ]
        result = fm.returns({"odds": 2, "states": states})
        self.assertAlmostEqual(result["expected_win_fraction"], 0.35)
        self.assertAlmostEqual(result["expected_loss_fraction"], 0.3)
        self.assertAlmostEqual(result["expected_refund_fraction"], 0.35)
        self.assertAlmostEqual(result["unit_ev"], 0.05)
        self.assertAlmostEqual(result["expected_gross_return"], 1.05)
        self.assertAlmostEqual(result["fair_odds"], 1 + 0.3 / 0.35)
        fair = fm.returns({"odds": result["fair_odds"], "states": states})
        self.assertAlmostEqual(fair["unit_ev"], 0)
        self.assertAlmostEqual(result["unit_ev"], math.fsum(s["probability"] * s["net_return_per_unit"] for s in result["states"]))

    def test_void_only_and_no_winning_stake(self):
        void = fm.returns({"odds": 2, "states": [{"probability": 1, "win_fraction": 0, "loss_fraction": 0}]})
        self.assertEqual(void["unit_ev"], 0)
        self.assertIsNone(void["fair_odds"])
        self.assertEqual(void["fair_odds_status"], "any_odds")
        loss = fm.returns({"odds": 2, "states": [{"probability": 1, "win_fraction": 0, "loss_fraction": 0.5}]})
        self.assertEqual(loss["unit_ev"], -0.5)
        self.assertEqual(loss["fair_odds_status"], "no_finite_break_even")
        split = fm.returns({"odds": 2, "states": [{"probability": 1, "win_fraction": 0.9, "loss_fraction": 0.1}]})
        self.assertEqual(split["expected_refund_fraction"], 0)


class ValidationAndCliTests(unittest.TestCase):
    def test_malformed_missing_nonfinite_and_out_of_bound_values(self):
        bad = [
            (fm.goals, []),
            (fm.goals, {"home_mean": 1}),
            (fm.goals, {"home_mean": 1, "away_mean": 1, "typo": 2}),
            (fm.goals, {"home_mean": -1, "away_mean": 1}),
            (fm.goals, {"home_mean": float("nan"), "away_mean": 1}),
            (fm.goals, {"home_mean": float("inf"), "away_mean": 1}),
            (fm.goals, {"home_mean": True, "away_mean": 1}),
            (fm.goals, {"home_mean": 101, "away_mean": 1}),
            (fm.goals, {"home_mean": 1, "away_mean": 1, "top_n": 1.5}),
            (fm.counts, {"mean": 2, "scenarios": []}),
            (fm.counts, {"scenarios": [{"probability": 0.9, "mean": 2}]}),
            (fm.counts, {"scenarios": [{"probability": 1}]}),
            (fm.counts, {"mean": 1, "dispersion": 0}),
            (fm.counts, {"mean": 1, "dispersion": None}),
            (fm.counts, {"mean": 1, "quantiles": [1]}),
            (fm.counts, {"mean": 1, "thresholds": [-1]}),
            (fm.counts, {"mean": 1, "thresholds": [True]}),
            (fm.pool_rate, {"events": 1, "minutes": 0, "prior_per90": 1, "prior_minutes": 90}),
            (fm.pool_rate, {"events": 0, "minutes": 0, "prior_per90": 1, "prior_minutes": 0}),
            (fm.pool_rate, {"minutes": 90, "prior_per90": 1, "prior_minutes": 90}),
            (fm.odds, {"prices": {"home": 2}}),
            (fm.odds, {"prices": {"yes": 0.9, "no": 2}}),
            (fm.odds, {"prices": {"yes": 2, "no": 2}, "probabilities": {"yes": 1}}),
            (fm.odds, {"prices": {"yes": 2, "no": 2}, "probabilities": {"yes": 0.4, "no": 0.4}}),
            (fm.returns, {"odds": 2, "states": []}),
            (fm.returns, {"odds": 2, "states": [{"probability": 1, "win_fraction": 0.8, "loss_fraction": 0.5}]}),
            (fm.returns, {"odds": 2, "states": [{"probability": 1, "win_fraction": -0.1, "loss_fraction": 0}]}),
        ]
        for function, request in bad:
            with self.subTest(function=function.__name__, request=request):
                with self.assertRaises(fm.InputError):
                    function(request)

    def test_quantile_search_has_a_finite_limit(self):
        with self.assertRaisesRegex(fm.InputError, "count limit"):
            fm.counts({"mean": 10000, "dispersion": 0.0001, "quantiles": [0.99999]})

    def call_cli(self, command, source="", *extra):
        return subprocess.run([sys.executable, str(SCRIPT), command, *extra], input=source,
                              text=True, capture_output=True, timeout=15, check=False)

    def test_cli_stdin_input_file_and_help(self):
        good = self.call_cli("goals", '{"home_mean":0,"away_mean":0}')
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        self.assertEqual(json.loads(good.stdout)["one_x_two"]["draw"], 1)
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "input.json"
            path.write_text('{"mean":2,"dispersion":1,"quantiles":[0.5]}', encoding="utf-8")
            result = self.call_cli("counts", "", "--input", str(path))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(json.loads(result.stdout)["predictive_quantiles"][0]["count"], 1)
        help_result = self.call_cli("--help")
        self.assertEqual(help_result.returncode, 0)
        self.assertIn("pool-rate", help_result.stdout)

    def test_cli_bad_json_nonfinite_duplicates_and_unknown_arguments(self):
        bad = [
            ("goals", '{"home_mean":NaN,"away_mean":1}'),
            ("goals", '{"home_mean":1e999,"away_mean":1}'),
            ("goals", '{"home_mean":1,"home_mean":2,"away_mean":1}'),
            ("goals", "{"),
            ("goals", '{"home_mean":1}'),
            ("unknown-command", "{}"),
        ]
        for command, source in bad:
            with self.subTest(command=command, source=source):
                result = self.call_cli(command, source)
                self.assertEqual(result.returncode, 2)
                self.assertIn("error", json.loads(result.stdout))
                self.assertEqual(result.stderr, "")
        missing = self.call_cli("counts", "", "--input", "/does-not-exist/forecast-input.json")
        self.assertEqual(missing.returncode, 2)
        self.assertIn("error", json.loads(missing.stdout))


if __name__ == "__main__":
    unittest.main()
