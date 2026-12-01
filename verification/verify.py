#!/usr/bin/env python3
"""Numerical checks for the rank-assisted SWAP measurement."""

import argparse
from itertools import product

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog, minimize_scalar


TOLERANCE = 2e-9


def swap_operator(dimension):
    return np.eye(dimension**2).reshape((dimension,) * 4).transpose(1, 0, 2, 3).reshape(
        dimension**2, dimension**2
    )


def sector_projectors(dimension):
    identity = np.eye(dimension**2)
    swap = swap_operator(dimension)
    return ((identity + swap) / 2, (identity - swap) / 2)


def ideal_experiment(dimension, rank):
    symmetric = (rank + 1) / (dimension + 1)
    antisymmetric = (rank - 1) / (dimension - 1)
    return np.array([[symmetric, 0], [0, antisymmetric], [1 - symmetric, 1 - antisymmetric]])


def verify_cyclic_measurement(dimension, rank):
    effects = np.zeros((3, dimension**2, dimension**2))
    alice_completeness = np.zeros((dimension, dimension))
    small_projectors = sector_projectors(rank)
    for shift in range(dimension):
        window = np.eye(dimension)[(shift + np.arange(rank)) % dimension]
        alice_kraus = window / np.sqrt(rank)
        alice_completeness += alice_kraus.T @ alice_kraus
        match_kraus = np.kron(alice_kraus, window)
        for index, projector in enumerate(small_projectors):
            effects[index] += match_kraus.T @ projector @ match_kraus
        effects[2] += np.kron(alice_kraus.T @ alice_kraus, np.eye(dimension) - window.T @ window)

    np.testing.assert_allclose(alice_completeness, np.eye(dimension), atol=TOLERANCE)
    np.testing.assert_allclose(sum(effects), np.eye(dimension**2), atol=TOLERANCE)
    for effect in effects:
        assert np.linalg.eigvalsh(effect).min() >= -TOLERANCE

    normalized_sectors = [projector / np.trace(projector) for projector in sector_projectors(dimension)]
    observed = np.einsum("ijk,lkj->il", effects, normalized_sectors)
    np.testing.assert_allclose(observed, ideal_experiment(dimension, rank), atol=TOLERANCE)


def ppt_block_constraints(dimension, rank):
    """Eigenvalues of the effect and its complement after Bob's transpose."""
    rows = []
    resource_signs = (1,) if rank == 1 else (1, -1)
    # Partial transpose sends the data SWAP to d times the entangled projector.
    for on_data_projector, resource_sign in product((False, True), resource_signs):
        data_swap_eigenvalue = dimension if on_data_projector else 0
        data_eigenvalues = np.array([1 + data_swap_eigenvalue, 1 - data_swap_eigenvalue]) / 2
        # Partial transpose sends the entangled resource projector to SWAP/k.
        resource_eigenvalues = (
            np.array([1.0]) if rank == 1 else np.array([resource_sign / rank, 1 - resource_sign / rank])
        )
        rows.append(np.kron(data_eigenvalues, resource_eigenvalues))
    return np.vstack((rows, -np.array(rows))), np.r_[np.ones(len(rows)), np.zeros(len(rows))]


def outcome_probability_matrix(rank, fidelity):
    if rank == 1:
        return np.eye(2)
    return np.kron(np.eye(2), [fidelity, 1 - fidelity])


def maximize_ppt(dimension, rank, fidelity, direction, probability_constraint=None):
    inequalities, upper_bounds = ppt_block_constraints(dimension, rank)
    outcomes = outcome_probability_matrix(rank, fidelity)
    equalities = None
    targets = None
    if probability_constraint is not None:
        combination, target = probability_constraint
        equalities = [combination @ outcomes]
        targets = [target]
    result = linprog(
        -(direction @ outcomes),
        A_ub=inequalities,
        b_ub=upper_bounds,
        A_eq=equalities,
        b_eq=targets,
        bounds=(0, 1),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    return -result.fun


def verify_ideal_ppt_frontier(max_dimension, num_directions):
    angles = np.linspace(0, 2 * np.pi, num_directions, endpoint=False)
    directions = np.column_stack((np.cos(angles), np.sin(angles)))
    cases = 0
    max_error = 0.0
    for dimension in range(2, max_dimension + 1):
        for rank in range(1, dimension + 1):
            experiment = ideal_experiment(dimension, rank)
            # A binary postprocessing independently accepts each flag with a probability in [0, 1].
            expected = np.maximum(0, directions @ experiment.T).sum(axis=1)
            observed = [maximize_ppt(dimension, rank, 1.0, direction) for direction in directions]
            max_error = max(max_error, np.max(np.abs(observed - expected)))
            cases += len(directions)
    assert max_error <= TOLERANCE, f"PPT support-function discrepancy {max_error:.3g}"
    return cases, max_error


def noisy_swap_experiment(dimension, rank, fidelity):
    match = ideal_experiment(dimension, rank).diagonal()[:2]
    shrink = (rank**2 * fidelity - 1) / (rank**2 - 1)
    post_teleportation_swap_mean = shrink * np.array([1, -1]) + (1 - shrink) / rank
    plus = match * (1 + post_teleportation_swap_mean) / 2
    minus = match - plus
    return np.array([plus, minus, 1 - match])


def verify_noisy_ppt(dimension, rank):
    directions = np.array([[1.0, 0], [0, 1.0], [1.0, -1], [-1.0, 1], [2.0, -1], [-1.0, 2]])
    prior_direction = np.array([dimension + 1, 1 - dimension]) / 2
    for fidelity in (0.01, 1 / rank, (1 + 1 / rank) / 2, 0.99):
        observed_plus = maximize_ppt(dimension, rank, fidelity, directions[0], (directions[1], 0))
        observed_minus = maximize_ppt(dimension, rank, fidelity, directions[1], (directions[0], 0))
        transpose_norm = max(1, rank * fidelity)
        expected_plus = (1 + transpose_norm) / (dimension + 1)
        np.testing.assert_allclose(observed_plus, expected_plus, atol=TOLERANCE)
        np.testing.assert_allclose(observed_minus, 0, atol=TOLERANCE)

        # The explicit PPT effect has only a symmetric data block.
        certificate = [[2 / (dimension + 1)] * 2 + [0, 0]]
        certificate.append([(rank + 1) / (dimension + 1), 1 / (dimension + 1), 0, 0])
        inequalities, upper_bounds = ppt_block_constraints(dimension, rank)
        for effect in np.array(certificate):
            assert np.max(inequalities @ effect - upper_bounds) <= TOLERANCE
            assert np.min(effect) >= -TOLERANCE and np.max(effect) <= 1 + TOLERANCE

        # The direct noisy-teleportation protocol must be inside the PPT region.
        experiment = noisy_swap_experiment(dimension, rank, fidelity)
        np.testing.assert_allclose(experiment.sum(axis=0), [1, 1], atol=TOLERANCE)
        assert np.min(experiment) >= -TOLERANCE
        achievable = np.maximum(0, directions @ experiment.T).sum(axis=1)
        outer = np.array([maximize_ppt(dimension, rank, fidelity, direction) for direction in directions])
        assert np.max(achievable - outer) <= TOLERANCE

        balanced_bias = maximize_ppt(dimension, rank, fidelity, directions[2], (np.ones(2), 1))
        np.testing.assert_allclose(balanced_bias, transpose_norm / dimension, atol=TOLERANCE)
        if fidelity >= 1 / rank:
            weighted_priors = np.maximum(0, experiment @ prior_direction).sum()
            np.testing.assert_allclose(weighted_priors, (1 + transpose_norm) / 2, atol=TOLERANCE)


def verify_pure_resource_teleportation(rank):
    weights = np.arange(1, rank + 1, dtype=float)
    weights /= weights.sum()
    resource = np.diag(np.sqrt(weights))
    resource_density = np.outer(resource.ravel(), resource.ravel()).reshape((rank,) * 4)
    resource_transpose = resource_density.transpose(0, 3, 2, 1).reshape(rank**2, rank**2)
    transpose_norm = np.abs(np.linalg.eigvalsh(resource_transpose)).sum()
    fidelity = (np.trace(resource) ** 2) / rank
    np.testing.assert_allclose(transpose_norm, rank * fidelity, atol=TOLERANCE)

    sequence = np.arange(rank)
    shift = np.roll(np.eye(rank), 1, axis=0)
    phases = np.diag(np.exp(2j * np.pi * sequence / rank))
    kraus_operators = []
    for shift_index, phase_index in product(range(rank), repeat=2):
        unitary = np.linalg.matrix_power(shift, shift_index) @ np.linalg.matrix_power(phases, phase_index)
        bell_vector = unitary.T / np.sqrt(rank)
        correction = unitary.T
        kraus_operators.append(correction @ resource.T @ bell_vector.conj().T)
    np.testing.assert_allclose(sum(kraus.conj().T @ kraus for kraus in kraus_operators), np.eye(rank), atol=TOLERANCE)

    swap = swap_operator(rank)
    for sign, sector in zip((1, -1), sector_projectors(rank)):
        post_teleportation = np.zeros((rank**2, rank**2), dtype=complex)
        for kraus in kraus_operators:
            extended_kraus = np.kron(kraus, np.eye(rank))
            post_teleportation += extended_kraus @ sector @ extended_kraus.conj().T
        swap_mean = np.trace(swap @ post_teleportation) / np.trace(sector)
        expected_mean = (1 + sign * transpose_norm) / (rank + sign)
        np.testing.assert_allclose(swap_mean, expected_mean, atol=TOLERANCE)


def maximum_variance(experiment, scores):
    endpoint_second_moments = experiment.T @ scores**2
    slope = (endpoint_second_moments[0] - endpoint_second_moments[1]) / 2
    parameter = np.clip(slope / 2, 0, 1)
    return endpoint_second_moments.mean() + slope * parameter - parameter**2


def inverse_information(dimension, rank):
    if rank == dimension:
        return 1.0
    if rank == 1:
        parameter = min(1.0, (dimension - 1) / 2)
        return (1 + parameter) * (dimension - parameter)

    polynomial = Polynomial([1, 0, -1]) * Polynomial([dimension, -1])
    denominator = Polynomial([rank, -1])
    derivative_numerator = polynomial.deriv() * denominator + polynomial
    parameters = [0.0, 1.0]
    for root in derivative_numerator.roots():
        if abs(root.imag) <= TOLERANCE and 0 < root.real < 1:
            parameters.append(root.real)
    return max(polynomial(parameter) / denominator(parameter) for parameter in parameters)


def verify_risk(dimension, rank):
    experiment = ideal_experiment(dimension, rank)
    experiment = experiment[experiment.sum(axis=1) > 0]
    scores = np.linalg.lstsq(experiment.T, np.array([1, -1]), rcond=None)[0]
    baseline_risk = maximum_variance(experiment, scores)
    if len(scores) == 3:
        # Exact unbiasedness leaves a line of scores. At f=0, every outcome
        # has positive mass, which bounds the norm of any improving score.
        _, _, directions = np.linalg.svd(experiment.T)
        free_direction = directions[-1]
        min_probability = (experiment.sum(axis=1) / 2).min()
        radius = np.sqrt(baseline_risk / min_probability)
        optimum = minimize_scalar(
            lambda coordinate: maximum_variance(experiment, scores + coordinate * free_direction),
            bounds=(-radius, radius),
            method="bounded",
            options={"xatol": 1e-12},
        )
        if not optimum.success:
            raise RuntimeError(optimum.message)
        scores += optimum.x * free_direction
    np.testing.assert_allclose(experiment.T @ scores, [1, -1], atol=TOLERANCE)
    expected = inverse_information(dimension, rank)
    np.testing.assert_allclose(maximum_variance(experiment, scores), expected, atol=TOLERANCE)
    assert dimension / rank - TOLERANCE <= expected <= 2 * dimension / rank + TOLERANCE

    # Independent LP for the smallest possible maximum absolute unbiased score.
    identity = np.eye(len(scores))
    upper_bounds = np.column_stack((np.vstack((identity, -identity)), -np.ones(2 * len(scores))))
    result = linprog(
        np.r_[np.zeros(len(scores)), 1.0],
        A_ub=upper_bounds,
        b_ub=np.zeros(2 * len(scores)),
        A_eq=np.column_stack((experiment.T, np.zeros(2))),
        b_eq=[1, -1],
        bounds=[(None, None)] * len(scores) + [(0, None)],
        method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    np.testing.assert_allclose(result.fun, dimension / rank, atol=TOLERANCE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-dimension", type=int, default=12, help="maximum dimension for ideal LPs and risk checks")
    parser.add_argument("--directions", type=int, default=32, help="number of binary support-function directions")
    args = parser.parse_args()
    if args.max_dimension < 2 or args.directions < 4:
        parser.error("use --max-dimension at least 2 and --directions at least 4")

    num_cases, max_error = verify_ideal_ppt_frontier(args.max_dimension, args.directions)
    print(f"Ideal binary PPT frontier: {num_cases} LPs, maximum discrepancy {max_error:.3g}.")

    matrix_cases = 0
    noisy_cases = 0
    risk_cases = 0
    for dimension in range(2, args.max_dimension + 1):
        for rank in range(1, dimension + 1):
            if dimension <= 8:
                verify_cyclic_measurement(dimension, rank)
                matrix_cases += 1
            if dimension <= 8 and rank >= 2:
                verify_noisy_ppt(dimension, rank)
                noisy_cases += 4
            verify_risk(dimension, rank)
            risk_cases += 1
    print(f"Cyclic-window effect matrices: {matrix_cases} dimension/rank pairs.")
    print(f"Noisy isotropic resource: {noisy_cases} dimension/rank/fidelity triples.")
    print(f"Unbiased minimax variance and score range: {risk_cases} dimension/rank pairs.")
    pure_ranks = range(2, min(args.max_dimension, 5) + 1)
    for rank in pure_ranks:
        verify_pure_resource_teleportation(rank)
    print(f"Nonmaximally entangled pure-resource teleportation: {len(pure_ranks)} ranks.")


if __name__ == "__main__":
    main()
