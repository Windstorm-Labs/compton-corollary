#!/usr/bin/env python3
"""Reproduce the comparison table from Paper 16 (The Compton Corollary).

Computes the ratios of 2·dim(adj G) to e^(2π) for the five Cartan-exceptional
simple Lie algebras and prints them in both linear and log₂ form. This is
the entire computational content of the paper — one transcendental constant
against five integers from the classification of simple Lie algebras.

The paper's headline number — E₈ at 92.6% (linear) / 98.8% (log₂) of the
formal Compton-Bekenstein ceiling e^(2π) ≈ 535.49 — is reproduced exactly.
"""
import math


def compton_bekenstein_ceiling() -> float:
    """The formal Hilbert-space dimension ceiling at the Compton scale.

    Bekenstein's bound at R = λ̄_C with E = mc² gives S_max = 2π k_B,
    equivalently D ≤ e^(2π). Mass-independent: the m in E cancels the 1/m
    in λ̄_C = ℏ/(mc).
    """
    return math.exp(2 * math.pi)


def main() -> None:
    ceiling = compton_bekenstein_ceiling()
    log_ceiling = math.log2(ceiling)
    print(f"Compton-scale Bekenstein ceiling: e^(2π) ≈ {ceiling:.4f}")
    print(f"                                  log₂ = {log_ceiling:.4f} qubits")
    print()

    # The five Cartan-exceptional simple Lie algebras
    exceptional = [
        ("G₂", 14),
        ("F₄", 52),
        ("E₆", 78),
        ("E₇", 133),
        ("E₈", 248),
    ]

    print(f"{'Group':<6} {'dim adj':>10} {'D=2·dim(adj)':>14} "
          f"{'D / e^(2π)':>14} {'log₂D / log₂e^(2π)':>22}")
    print("-" * 72)
    for name, dim_adj in exceptional:
        D = 2 * dim_adj
        linear_ratio = D / ceiling
        log_ratio = math.log2(D) / log_ceiling
        print(f"{name:<6} {dim_adj:>10} {D:>14} "
              f"{linear_ratio:>13.1%} {log_ratio:>21.1%}")


if __name__ == "__main__":
    main()
