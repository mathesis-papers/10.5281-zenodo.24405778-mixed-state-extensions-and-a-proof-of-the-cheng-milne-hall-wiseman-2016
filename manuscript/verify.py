import itertools
import json
from fractions import Fraction


def action(word, basis):
    bits = list(basis)
    phase = 0
    for position, letter in enumerate(word):
        bit = bits[position]
        if letter == 'X':
            bits[position] = 1 - bit
        elif letter == 'Y':
            bits[position] = 1 - bit
            phase += 1 if bit == 0 else 3
        elif letter == 'Z':
            phase += 2 * bit
        else:
            assert letter == 'I'
    return tuple(bits), phase % 4


def compose(left, right, basis):
    middle, right_phase = action(right, basis)
    output, left_phase = action(left, middle)
    return output, (left_phase + right_phase) % 4


def expectation(word, support):
    values = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    real, imaginary = 0, 0
    for basis in support:
        output, phase = action(word, basis)
        if output in support:
            real += values[phase][0]
            imaginary += values[phase][1]
    assert imaginary == 0
    return Fraction(real, len(support))


def determinant(matrix):
    total = Fraction(0)
    for permutation in itertools.permutations(range(3)):
        inversions = sum(permutation[left] > permutation[right]
                         for left in range(3) for right in range(left + 1, 3))
        product = Fraction((-1) ** inversions)
        for row in range(3):
            product *= matrix[row][permutation[row]]
        total += product
    return total


def weighted_expectation(word, amplitudes):
    phase_values = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    real, imaginary = Fraction(0), Fraction(0)
    for basis, amplitude in amplitudes.items():
        output, phase = action(word, basis)
        coefficient = amplitude * amplitudes.get(output, Fraction(0))
        real += coefficient * phase_values[phase][0]
        imaginary += coefficient * phase_values[phase][1]
    assert imaginary == 0
    return real


def complementary_controls(indexed):
    examples = {
        'product': {(0, 0, 0, 0): Fraction(1)},
        'bell_AB': {(0, 0, 0, 0): Fraction(3, 5),
                    (1, 1, 0, 0): Fraction(4, 5)},
        'generalized_ghz': {(0, 0, 0, 0): Fraction(3, 5),
                            (1, 1, 1, 1): Fraction(4, 5)},
        'w_4': {basis: Fraction(1, 2)
                for basis in itertools.product(range(2), repeat=4) if sum(basis) == 1},
        'all_plus_product': {basis: Fraction(1, 4)
                              for basis in itertools.product(range(2), repeat=4)},
    }
    controls = {}
    for name, amplitudes in examples.items():
        assert sum(amplitude ** 2 for amplitude in amplitudes.values()) == 1
        star = sum(weighted_expectation(word, amplitudes) ** 2 for word in indexed.values())
        local = sum(weighted_expectation(axis + 'III', amplitudes) ** 2 for axis in 'XYZ')
        triple = sum(weighted_expectation('I' + ''.join(axes), amplitudes) ** 2
                     for axes in itertools.product('XYZ', repeat=3))
        assert star == 3 + local - triple
        assert triple >= local and star <= 3
        controls[name] = {'star_squared_sum': str(star), 'A_bloch_squared': str(local),
                          'BCD_three_body_squared': str(triple)}
    assert controls['generalized_ghz']['A_bloch_squared'] == '49/625'
    assert controls['w_4']['star_squared_sum'] == '3/2'
    return controls


def main():
    basis_states = list(itertools.product(range(2), repeat=4))
    axes = 'XYZ'
    indexed = {}
    for target, first, second in itertools.product(range(3), repeat=3):
        letters = ['I'] * 4
        letters[0] = axes[first]
        letters[target + 1] = axes[second]
        indexed[target, first, second] = ''.join(letters)
    assert len(set(indexed.values())) == 27
    groups = [[indexed[target, (group + target) % 3, second]
               for target, second in itertools.product(range(3), repeat=2)]
              for group in range(3)]
    assert sorted(itertools.chain.from_iterable(groups)) == sorted(indexed.values())
    for word in indexed.values():
        for basis in basis_states:
            assert compose(word, word, basis) == (basis, 0)
            output, phase = action(word, basis)
            reverse, reverse_phase = action(word, output)
            assert reverse == basis and (phase + reverse_phase) % 4 == 0
    checked_pairs = 0
    for group in groups:
        assert len(group) == len(set(group)) == 9
        for left, right in itertools.combinations(group, 2):
            for basis in basis_states:
                forward, phase = compose(left, right, basis)
                backward, reverse_phase = compose(right, left, basis)
                assert forward == backward and (phase - reverse_phase) % 4 == 2
            checked_pairs += 1
    supports = {
        'product_0000': [(0, 0, 0, 0)],
        'ghz_4': [(0, 0, 0, 0), (1, 1, 1, 1)],
        'bell_AB_product_CD': [(0, 0, 0, 0), (1, 1, 0, 0)],
    }
    witnesses = {}
    for name, support in supports.items():
        correlations = {key: expectation(word, support) for key, word in indexed.items()}
        squared_sum = sum(value ** 2 for value in correlations.values())
        assert squared_sum == 3
        matrices = [[[correlations[target, first, second] for second in range(3)]
                     for first in range(3)] for target in range(3)]
        determinants = [determinant(matrix) for matrix in matrices]
        witnesses[name] = {'squared_correlation_sum': str(squared_sum),
                           'correlation_determinants': list(map(str, determinants))}
    assert witnesses['bell_AB_product_CD']['correlation_determinants'] == ['-1', '0', '0']
    for word in indexed.values():
        trace_real, trace_imaginary = 0, 0
        for basis in basis_states:
            output, phase = action(word, basis)
            if output == basis:
                trace_real += (1, 0, -1, 0)[phase]
                trace_imaginary += (0, 1, 0, -1)[phase]
        assert trace_real == trace_imaginary == 0
    counts = {}
    for leaves in range(3, 13):
        triples = list(itertools.combinations(range(leaves), 3))
        multiplicity = (leaves - 1) * (leaves - 2) // 2
        assert all(sum(leaf in triple for triple in triples) == multiplicity
                   for leaf in range(leaves))
        assert Fraction(3 * len(triples), multiplicity) == leaves
        counts[str(leaves)] = {'triples': len(triples), 'multiplicity': multiplicity}
    result = {
        'arithmetic': 'integer permutations and fourth-root phases; rational expectations',
        'distinct_observables': 27,
        'group_sizes': list(map(len, groups)),
        'partition': groups,
        'anticommuting_unordered_pairs': checked_pairs,
        'basis_vectors_per_identity': 16,
        'anticommutation_basis_checks': checked_pairs * 16,
        'involution_basis_checks': 27 * 16,
        'hermiticity_basis_checks': 27 * 16,
        'witnesses': witnesses,
        'complementary_controls': complementary_controls(indexed),
        'maximally_mixed_squared_sum': '0',
        'triple_count_controls': counts,
        'coverage': 'Finite Pauli identities, equality examples, and subset-count controls. '
                    'The inequalities for arbitrary density matrices and the ellipsoid '
                    'consequences follow from the written proofs in note.tex.',
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
