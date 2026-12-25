"""sigmagraph: valuation-weighted sigma-graphs of integers.

Companion code to the notes "Odd Perfect Numbers as Edge-Weighted Digraphs"
(see notes/ in the repository).
"""

from .arith import (abundancy, big_omega, classify, cyclotomic_layers,
                    edge_type, factor, local_sigma, omega, order,
                    primitive_prime_divisors, sigma, sigma0, sigma_r,
                    spoof_sigma, valuation)
from .graph import SigmaGraph
from .layers import CyclotomicBlowup, Layer, Contribution
from .divisors import (deficient_twin, divisor_graph_edges,
                       edge_weighted_abundancy, exponent_pattern,
                       hasse_graph_edges, partition_function,
                       top_weighted_degree)
from .data import MULTIPERFECT, DESCARTES_SPOOF
from .cuts import (Status, any_fail, Check, CutResult, OPNCutResult, extended_cut, opn_cut,
                   valuation_balance, opn_balance, opn_capacity,
                   opn_layer_capacity, formal_abundancy)

__all__ = [
    "SigmaGraph", "CyclotomicBlowup", "Layer", "Contribution", "abundancy", "big_omega", "classify", "cyclotomic_layers",
    "edge_type", "factor", "local_sigma", "omega", "order",
    "primitive_prime_divisors", "sigma", "sigma0", "sigma_r", "spoof_sigma",
    "valuation", "deficient_twin", "divisor_graph_edges",
    "edge_weighted_abundancy", "exponent_pattern", "hasse_graph_edges",
    "partition_function", "top_weighted_degree", "MULTIPERFECT",
    "DESCARTES_SPOOF",
    "Status", "any_fail", "Check", "CutResult", "OPNCutResult", "extended_cut", "opn_cut",
    "valuation_balance", "opn_balance", "opn_capacity",
    "opn_layer_capacity", "formal_abundancy",
]

__version__ = "0.1.0"
