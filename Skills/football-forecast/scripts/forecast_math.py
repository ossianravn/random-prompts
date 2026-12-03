#!/usr/bin/env python3
"""Deterministic football probability arithmetic; Python standard library only.

Run ``python3 forecast_math.py --help`` for the JSON interface. No inputs are
estimated or fitted. Successful results and errors are JSON on stdout; errors
exit with status 2. The only files opened by this program are --input files.
"""

import argparse
import heapq
import json
import math
import sys


class InputError(ValueError):
    """Invalid input or an explicitly bounded numerical calculation."""


WEIGHT_TOLERANCE = 1e-12
TAIL_TOLERANCE = 5e-14
ITERATION_TOLERANCE = 2e-14
MAX_ITERATIONS = 20000
MAX_SCENARIOS = 32
MAX_GOAL_MEAN = 100.0
MAX_COUNT_MEAN = 10000.0
MAX_COUNT = 1000000


def _object(value, name):
    if not isinstance(value, dict) or not all(isinstance(k, str) for k in value):
        raise InputError(f"{name} must be a JSON object with string keys")
    return value


def _fields(value, required, optional=(), name="input"):
    value = _object(value, name)
    missing = set(required) - value.keys()
    extra = value.keys() - set(required) - set(optional)
    if missing:
        raise InputError(f"{name} is missing: {', '.join(sorted(missing))}")
    if extra:
        raise InputError(f"{name} has unknown fields: {', '.join(sorted(extra))}")
    return value


def _number(value, name, minimum=None, maximum=None, positive=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InputError(f"{name} must be a finite number")
    try:
        value = float(value)
    except OverflowError as exc:
        raise InputError(f"{name} must be a finite number") from exc
    if not math.isfinite(value):
        raise InputError(f"{name} must be a finite number")
    if positive and value <= 0:
        raise InputError(f"{name} must be greater than zero")
    if minimum is not None and value < minimum:
        raise InputError(f"{name} must be at least {minimum}")
    if maximum is not None and value > maximum:
        raise InputError(f"{name} must be at most {maximum}")
    return value


def _integer(value, name, minimum=0, maximum=MAX_COUNT):
    if isinstance(value, bool) or not isinstance(value, int):
        raise InputError(f"{name} must be an integer")
    if not minimum <= value <= maximum:
        raise InputError(f"{name} must be between {minimum} and {maximum}")
    return value


def _array(value, name, maximum, nonempty=False):
    if not isinstance(value, list):
        raise InputError(f"{name} must be an array")
    if len(value) > maximum or (nonempty and not value):
        raise InputError(f"{name} must contain {'1' if nonempty else '0'} to {maximum} items")
    return value


def _weights(values, name):
    values = [_number(v, f"{name}[{i}]", 0, 1) for i, v in enumerate(values)]
    total = math.fsum(values)
    if abs(total - 1.0) > WEIGHT_TOLERANCE:
        raise InputError(f"{name} must sum to 1 (received {total:.17g})")
    # Remove only floating-point discrepancies after validating the sum.
    return [v / total for v in values]


def _finite(value, name):
    if not math.isfinite(value):
        raise InputError(f"{name} exceeds the finite numerical range")
    return value


def _unit(value):
    if not math.isfinite(value) or value < -1e-10 or value > 1 + 1e-10:
        raise InputError("numerical probability calculation lost precision")
    return min(1.0, max(0.0, value))


def _scenarios(data, mean_names, maximum):
    direct = [name in data for name in mean_names]
    if "scenarios" in data:
        if any(direct):
            raise InputError("supply direct means or scenarios, not both")
        raw = _array(data["scenarios"], "scenarios", MAX_SCENARIOS, nonempty=True)
        result = []
        for i, item in enumerate(raw):
            _fields(item, ("probability", *mean_names), name=f"scenarios[{i}]")
            result.append({
                "probability": item["probability"],
                **{name: _number(item[name], f"scenarios[{i}].{name}", 0, maximum)
                   for name in mean_names},
            })
        probabilities = _weights([item["probability"] for item in result], "scenario probabilities")
        for item, probability in zip(result, probabilities):
            item["probability"] = probability
        return result
    if not all(direct):
        raise InputError(f"supply {', '.join(mean_names)} or scenarios")
    return [{"probability": 1.0,
             **{name: _number(data[name], name, 0, maximum) for name in mean_names}}]


def _poisson_pmf(mean):
    """Finite PMF and geometric upper bound on its omitted right tail."""
    if mean == 0:
        return [1.0], 0.0
    values = [math.exp(-mean)]
    for n in range(512):
        next_probability = values[-1] * mean / (n + 1)
        if n + 2 > mean:
            bound = next_probability / (1 - mean / (n + 2))
            if bound <= TAIL_TOLERANCE:
                return values, bound
        values.append(next_probability)
    raise InputError("goal score support exceeded its numerical limit")


def _small_poisson_cdf(mean, maximum):
    probability = math.exp(-mean)
    terms = [probability]
    for n in range(1, maximum + 1):
        probability *= mean / n
        terms.append(probability)
    return _unit(math.fsum(terms))


def goals(data):
    _fields(data, (), ("home_mean", "away_mean", "scenarios", "top_n"))
    scenarios = _scenarios(data, ("home_mean", "away_mean"), MAX_GOAL_MEAN)
    top_n = _integer(data.get("top_n", 10), "top_n", 1, 100)
    components = []
    tail_bounds = []
    for scenario in scenarios:
        if scenario["probability"] == 0:
            continue
        home, home_tail = _poisson_pmf(scenario["home_mean"])
        away, away_tail = _poisson_pmf(scenario["away_mean"])
        components.append((scenario["probability"], home, away))
        tail_bounds.append(scenario["probability"] * (home_tail + away_tail))
    home_size = max(len(item[1]) for item in components)
    away_size = max(len(item[2]) for item in components)
    grid = [[0.0] * away_size for _ in range(home_size)]
    for weight, home, away in components:
        for h, hp in enumerate(home):
            for a, ap in enumerate(away):
                grid[h][a] += weight * hp * ap
    cells = [(h, a, probability) for h, row in enumerate(grid)
             for a, probability in enumerate(row) if probability > 0]
    outcomes = {
        "home": math.fsum(p for h, a, p in cells if h > a),
        "draw": math.fsum(p for h, a, p in cells if h == a),
        "away": math.fsum(p for h, a, p in cells if h < a),
    }
    top = heapq.nsmallest(top_n, cells, key=lambda item: (-item[2], item[0], item[1]))
    totals = {}
    for maximum in (1, 2, 3):
        under = _unit(math.fsum(
            s["probability"] * _small_poisson_cdf(s["home_mean"] + s["away_mean"], maximum)
            for s in scenarios))
        totals[f"{maximum}.5"] = {"under": under, "over": 1 - under}
    btts = _unit(math.fsum(s["probability"] * -math.expm1(-s["home_mean"])
                           * -math.expm1(-s["away_mean"]) for s in scenarios))
    home_mean = math.fsum(s["probability"] * s["home_mean"] for s in scenarios)
    away_mean = math.fsum(s["probability"] * s["away_mean"] for s in scenarios)
    retained = math.fsum(p for _, _, p in cells)
    return {
        "model": "independent_poisson" if len(scenarios) == 1 else "mixture_of_independent_poisson",
        "scenarios": scenarios,
        "means": {"home": home_mean, "away": away_mean, "total": home_mean + away_mean},
        "one_x_two": outcomes,
        "top_exact_scores": [{"home_goals": h, "away_goals": a, "probability": p} for h, a, p in top],
        "totals": totals,
        "both_teams_to_score": {"yes": btts, "no": 1 - btts},
        "clean_sheets": {
            "home": math.fsum(s["probability"] * math.exp(-s["away_mean"]) for s in scenarios),
            "away": math.fsum(s["probability"] * math.exp(-s["home_mean"]) for s in scenarios),
        },
        "numerical_mass": {
            "retained": retained,
            "omitted": max(0.0, 1 - retained),
            "tail_upper_bound": math.fsum(tail_bounds),
            "one_x_two_sum": math.fsum(outcomes.values()),
            "home_max_goals": home_size - 1,
            "away_max_goals": away_size - 1,
            "roundoff_tolerance": 1e-12,
        },
    }


def _probability_pair(log_probability):
    """A probability and its complement, preserving small complements."""
    if math.isnan(log_probability) or log_probability > 1e-10:
        raise InputError("numerical probability calculation lost precision")
    log_probability = min(0.0, log_probability)
    return math.exp(log_probability), -math.expm1(log_probability)


def _gamma_pair(a, x):
    """Regularized lower/upper incomplete gamma; bounded series or fraction."""
    if x == 0:
        return 0.0, 1.0
    log_factor = a * math.log(x) - x - math.lgamma(a)
    if x < a + 1:
        term = total = 1 / a
        for i in range(1, MAX_ITERATIONS + 1):
            term *= x / (a + i)
            total += term
            if abs(term) <= abs(total) * ITERATION_TOLERANCE:
                return _probability_pair(log_factor + math.log(total))
    else:
        tiny = 1e-300
        b = x + 1 - a
        c = 1 / tiny
        d = 1 / b
        fraction = d
        for i in range(1, MAX_ITERATIONS + 1):
            numerator = -i * (i - a)
            b += 2
            d = numerator * d + b
            if abs(d) < tiny:
                d = math.copysign(tiny, d)
            c = b + numerator / c
            if abs(c) < tiny:
                c = math.copysign(tiny, c)
            d = 1 / d
            change = d * c
            fraction *= change
            if abs(change - 1) <= ITERATION_TOLERANCE:
                upper, lower = _probability_pair(log_factor + math.log(fraction))
                return lower, upper
    raise InputError("Poisson tail calculation did not converge within its iteration limit")


def _beta_fraction(a, b, x):
    """Incomplete-beta continued fraction; multiplication order avoids overflow."""
    tiny = 1e-300
    c = 1.0
    d = 1 - ((a + b) * x) / (a + 1)
    if abs(d) < tiny:
        d = math.copysign(tiny, d)
    d = 1 / d
    fraction = d
    for m in range(1, MAX_ITERATIONS + 1):
        twice = 2 * m
        numerators = (
            (m / (a + twice)) * (((b - m) * x) / (a + twice - 1)),
            -((a + m) / (a + twice)) * (((a + b + m) * x) / (a + twice + 1)),
        )
        for numerator in numerators:
            d = 1 + numerator * d
            if abs(d) < tiny:
                d = math.copysign(tiny, d)
            c = 1 + numerator / c
            if abs(c) < tiny:
                c = math.copysign(tiny, c)
            d = 1 / d
            change = d * c
            fraction *= change
        if abs(change - 1) <= ITERATION_TOLERANCE:
            if fraction <= 0 or not math.isfinite(fraction):
                break
            return fraction
    raise InputError("negative-binomial tail calculation did not converge within its iteration limit")


def _nb_log_zero(mean, dispersion):
    ratio = mean / dispersion
    if ratio == 0:  # Ratio underflow: the limiting product remains -mean.
        return -mean
    if math.isfinite(ratio):
        return -dispersion * math.log1p(ratio)
    return dispersion * (math.log(dispersion) - math.log(dispersion + mean))


def _stirling_correction(x):
    inverse = 1 / x
    square = inverse * inverse
    return inverse * (1 / 12 + square * (-1 / 360 + square * (1 / 1260
                       + square * (-1 / 1680 + square / 1188))))


def _log1p_minus_x(x):
    if x < 0.001:
        return x * x * (-0.5 + x * (1 / 3 + x * (-0.25 + x * (0.2
                       + x * (-1 / 6 + x * (1 / 7 - x / 8))))))
    return math.log1p(x) - x


def _nb_log_pmf(n, mean, dispersion):
    zero = _nb_log_zero(mean, dispersion)
    if n == 0:
        return zero
    if dispersion >= 32:
        # Stable log Gamma(k+n)/Gamma(k), including very large k. Terms through
        # x^-9 keep the Stirling correction accurate at this numerical cutoff.
        ratio = n / dispersion
        correction = ((dispersion + n - 0.5) * _log1p_minus_x(ratio)
                      + (n - 0.5) * ratio
                      + _stirling_correction(dispersion + n)
                      - _stirling_correction(dispersion))
        return (zero + n * (math.log(mean) - math.log1p(mean / dispersion))
                - math.lgamma(n + 1) + correction)
    log_q = math.log(mean) - math.log(dispersion + mean)
    return (math.lgamma(n + dispersion) - math.lgamma(dispersion)
            - math.lgamma(n + 1) + zero + n * log_q)


def _count_cdf_sf(n, mean, dispersion):
    """Return P(X <= n), P(X > n), computing the small tail directly."""
    if n < 0:
        return 0.0, 1.0
    if mean == 0:
        return 1.0, 0.0
    if dispersion is None:
        lower_gamma, upper_gamma = _gamma_pair(n + 1, mean)
        return upper_gamma, lower_gamma
    log_zero = _nb_log_zero(mean, dispersion)
    if n == 0:
        return _probability_pair(log_zero)
    p = dispersion / (dispersion + mean)
    q = mean / (dispersion + mean)
    if dispersion < 1e-6 and p < 1e-8:
        # At tiny shape, most mass is at zero and subtracting a beta CDF from
        # one loses the entire tail. Here n <= 1e6 << mean/k, so sum the small
        # positive-count masses out of the accurately calculated nonzero mass.
        def positive_masses():
            mass = math.exp(log_zero)
            for j in range(1, n + 1):
                mass *= ((j - 1 + dispersion) / j) * q
                yield mass
        survival = _unit(-math.expm1(log_zero) - math.fsum(positive_masses()))
        return 1 - survival, survival
    log_q = math.log(mean) - math.log(dispersion + mean)
    log_front = _nb_log_pmf(n, mean, dispersion) + math.log(dispersion + n) + log_q
    if p < (dispersion + 1) / (dispersion + n + 3):
        fraction = _beta_fraction(dispersion, n + 1, p)
        return _probability_pair(log_front + math.log(fraction) - math.log(dispersion))
    fraction = _beta_fraction(n + 1, dispersion, q)
    survival, cdf = _probability_pair(log_front + math.log(fraction) - math.log(n + 1))
    return cdf, survival


def counts(data):
    _fields(data, (), ("mean", "scenarios", "dispersion", "thresholds", "quantiles"))
    scenarios = _scenarios(data, ("mean",), MAX_COUNT_MEAN)
    dispersion = None
    if "dispersion" in data:
        dispersion = _number(data["dispersion"], "dispersion", positive=True)
    thresholds = [_integer(n, f"thresholds[{i}]") for i, n in enumerate(
        _array(data.get("thresholds", []), "thresholds", 64))]
    quantiles = [_number(q, f"quantiles[{i}]", positive=True) for i, q in enumerate(
        _array(data.get("quantiles", [0.05, 0.5, 0.95]), "quantiles", 16))]
    if any(q >= 1 for q in quantiles):
        raise InputError("quantiles must be strictly between 0 and 1")
    mean = math.fsum(s["probability"] * s["mean"] for s in scenarios)
    variance = _finite(math.fsum(
        s["probability"] * (s["mean"] + (0 if dispersion is None else s["mean"] ** 2 / dispersion)
                             + (s["mean"] - mean) ** 2)
        for s in scenarios if s["probability"] > 0), "predictive variance")
    cache = {}

    def cdf_sf(n):
        if n not in cache:
            pairs = [(s["probability"], _count_cdf_sf(n, s["mean"], dispersion))
                     for s in scenarios if s["probability"] > 0]
            cache[n] = (_unit(math.fsum(w * pair[0] for w, pair in pairs)),
                        _unit(math.fsum(w * pair[1] for w, pair in pairs)))
        return cache[n]

    def quantile(probability):
        def reached(n):
            cdf, survival = cdf_sf(n)
            return cdf >= probability if probability <= 0.5 else survival <= 1 - probability
        if reached(0):
            return 0
        low, high = 0, max(1, math.ceil(mean))
        while not reached(high):
            if high == MAX_COUNT:
                raise InputError(f"requested predictive quantile exceeds the count limit {MAX_COUNT}")
            low, high = high, min(MAX_COUNT, high * 2)
        while high - low > 1:
            middle = (low + high) // 2
            if reached(middle):
                high = middle
            else:
                low = middle
        return high

    tails = []
    for threshold in thresholds:
        below, at_least = cdf_sf(threshold - 1)
        at_most, above = cdf_sf(threshold)
        tails.append({"threshold": threshold, "below": below, "at_most": at_most,
                      "at_least": at_least, "above": above})
    return {
        "model": "poisson" if dispersion is None else "negative_binomial",
        "scenarios": scenarios,
        "dispersion": dispersion,
        "mean": mean,
        "variance": variance,
        "thresholds": tails,
        "predictive_quantiles": [{"probability": q, "count": quantile(q)} for q in quantiles],
    }


def pool_rate(data):
    _fields(data, ("events", "minutes", "prior_per90", "prior_minutes"))
    events = _integer(data["events"], "events", maximum=10**12)
    minutes = _number(data["minutes"], "minutes", 0)
    prior_rate = _number(data["prior_per90"], "prior_per90", 0)
    prior_minutes = _number(data["prior_minutes"], "prior_minutes", 0)
    if minutes == 0 and events != 0:
        raise InputError("positive observed events require positive observed minutes")
    total_minutes = _finite(minutes + prior_minutes, "total minutes")
    if total_minutes == 0:
        raise InputError("observed minutes plus prior minutes must be positive")
    prior_events = _finite(prior_rate * (prior_minutes / 90), "prior expected events")
    total_events = _finite(events + prior_events, "total events including prior")
    return {
        "pooled_per90": _finite((events / total_minutes) * 90
                                + prior_rate * (prior_minutes / total_minutes), "pooled per90 rate"),
        "observed_per90": _finite((events / minutes) * 90, "observed per90 rate") if minutes else None,
        "prior_expected_events": prior_events,
        "total_events_including_prior": total_events,
        "total_minutes": total_minutes,
        "data_weight": minutes / total_minutes,
        "prior_weight": prior_minutes / total_minutes,
    }


def _fair_odds(probability):
    return _finite(1 / probability, "fair odds") if probability > 0 else None


def odds(data):
    _fields(data, ("prices",), ("probabilities",))
    raw_prices = _object(data["prices"], "prices")
    if not 2 <= len(raw_prices) <= 64 or any(not name.strip() for name in raw_prices):
        raise InputError("prices must have 2 to 64 nonempty outcome names for a complete market")
    prices = {name: _number(value, f"prices.{name}", 1) for name, value in raw_prices.items()}
    raw = {name: 1 / price for name, price in prices.items()}
    total = math.fsum(raw.values())
    normalized = {name: probability / total for name, probability in raw.items()}
    probabilities = None
    if "probabilities" in data:
        supplied = _object(data["probabilities"], "probabilities")
        if supplied.keys() != prices.keys():
            raise InputError("probabilities must have exactly the same outcome keys as prices")
        weights = _weights([supplied[name] for name in prices], "model probabilities")
        probabilities = dict(zip(prices, weights))
    return {
        "raw_probabilities": raw,
        "raw_probability_sum": total,
        "overround": total - 1,
        "normalized_probabilities": normalized,
        "market_fair_odds": {name: _fair_odds(p) for name, p in normalized.items()},
        "model_probabilities": probabilities,
        "model_fair_odds": ({name: _fair_odds(p) for name, p in probabilities.items()}
                            if probabilities is not None else None),
        "unit_ev": ({name: _finite(probabilities[name] * price - 1, "unit EV")
                     for name, price in prices.items()} if probabilities is not None else None),
    }


def returns(data):
    _fields(data, ("odds", "states"))
    price = _number(data["odds"], "odds", 1)
    raw = _array(data["states"], "states", 128, nonempty=True)
    states = []
    for i, state in enumerate(raw):
        _fields(state, ("probability", "win_fraction", "loss_fraction"), name=f"states[{i}]")
        win = _number(state["win_fraction"], f"states[{i}].win_fraction", 0, 1)
        loss = _number(state["loss_fraction"], f"states[{i}].loss_fraction", 0, 1)
        if win + loss > 1:
            raise InputError(f"states[{i}] win_fraction plus loss_fraction must be at most 1")
        states.append({"probability": state["probability"], "win_fraction": win,
                       "loss_fraction": loss, "refund_fraction": 1 - (win + loss)})
    weights = _weights([state["probability"] for state in states], "state probabilities")
    for state, weight in zip(states, weights):
        state["probability"] = weight
        state["net_return_per_unit"] = state["win_fraction"] * (price - 1) - state["loss_fraction"]
    win = math.fsum(s["probability"] * s["win_fraction"] for s in states)
    loss = math.fsum(s["probability"] * s["loss_fraction"] for s in states)
    refund = math.fsum(s["probability"] * s["refund_fraction"] for s in states)
    ev = _finite(win * (price - 1) - loss, "unit EV")
    fair = _finite(1 + loss / win, "fair odds") if win > 0 else None
    return {
        "odds": price,
        "states": states,
        "expected_win_fraction": win,
        "expected_loss_fraction": loss,
        "expected_refund_fraction": refund,
        "unit_ev": ev,
        "expected_gross_return": 1 + ev,
        "fair_odds": fair,
        "fair_odds_status": "finite" if win > 0 else ("any_odds" if loss == 0 else "no_finite_break_even"),
    }


COMMANDS = {"goals": goals, "counts": counts, "pool-rate": pool_rate, "odds": odds, "returns": returns}


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise InputError(message)


def _parser():
    parser = _Parser(
        description="Deterministic probability arithmetic from explicit JSON inputs; no fitting or network access.",
        epilog="Example: echo '{\"home_mean\":1.6,\"away_mean\":1.1}' | python3 forecast_math.py goals\n"
               "See references/calculation-tools.md for exact schemas and settlement conventions.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    subparsers = parser.add_subparsers(dest="command", required=True)
    descriptions = {
        "goals": "Independent Poisson scores: home_mean + away_mean, or probability-weighted scenarios; optional top_n.",
        "counts": "Count tails/quantiles: mean or scenarios; optional dispersion, thresholds and quantiles.",
        "pool-rate": "Pool events/minutes with an explicit prior_per90 and prior_minutes.",
        "odds": "Complete decimal prices mapping and optional complete model probabilities mapping.",
        "returns": "Settlement-aware EV: odds and states with probability, win_fraction and loss_fraction.",
    }
    for name, description in descriptions.items():
        sub = subparsers.add_parser(name, help=description, description=description)
        sub.add_argument("--input", metavar="PATH", default="-", help="JSON input file; omit or use - to read stdin")
    return parser


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InputError(f"duplicate JSON object key: {key}")
        result[key] = value
    return result


def _reject_constant(value):
    raise InputError(f"non-finite JSON number is not allowed: {value}")


def main(argv=None):
    try:
        args = _parser().parse_args(argv)
        if args.input == "-":
            source = sys.stdin.read()
        else:
            with open(args.input, encoding="utf-8") as handle:
                source = handle.read()
        data = json.loads(source, parse_constant=_reject_constant, object_pairs_hook=_unique_object)
        result = COMMANDS[args.command](data)
        print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
        return 0
    except (InputError, OSError, ValueError, OverflowError) as exc:
        print(json.dumps({"error": str(exc)}, sort_keys=True, allow_nan=False))
        return 2


if __name__ == "__main__":
    sys.exit(main())
