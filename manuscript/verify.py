import json
from fractions import Fraction


class Polynomial:
    def __init__(self, coefficients):
        if isinstance(coefficients, (int, Fraction)):
            coefficients = {(0, 0): Fraction(coefficients)}
        self.coefficients = {powers: Fraction(value) for powers, value in coefficients.items() if value}

    def __add__(self, other):
        other = other if isinstance(other, Polynomial) else Polynomial(other)
        result = dict(self.coefficients)
        for powers, value in other.coefficients.items():
            result[powers] = result.get(powers, Fraction(0)) + value
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({powers: -value for powers, value in self.coefficients.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Polynomial) else -Polynomial(other))

    def __mul__(self, other):
        other = other if isinstance(other, Polynomial) else Polynomial(other)
        result = {}
        for left_powers, left_value in self.coefficients.items():
            for right_powers, right_value in other.coefficients.items():
                powers = tuple(left + right for left, right in zip(left_powers, right_powers))
                result[powers] = result.get(powers, Fraction(0)) + left_value * right_value
        return Polynomial(result)

    __rmul__ = __mul__

    def __eq__(self, other):
        other = other if isinstance(other, Polynomial) else Polynomial(other)
        return self.coefficients == other.coefficients


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def multiply(left, right):
    return [[sum(first * second for first, second in zip(row, column))
             for column in transpose(right)] for row in left]


def apply_matrix(matrix, vector):
    return [sum(first * second for first, second in zip(row, vector)) for row in matrix]


def identity(size):
    return [[Fraction(row == column) for column in range(size)] for row in range(size)]


def inverse(matrix):
    size = len(matrix)
    augmented = [list(map(Fraction, row)) + unit for row, unit in zip(matrix, identity(size))]
    for column in range(size):
        pivot = next(row for row in range(column, size) if augmented[row][column])
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        augmented[column] = [value / divisor for value in augmented[column]]
        for row in range(size):
            if row != column:
                factor = augmented[row][column]
                augmented[row] = [value - factor * pivot_value
                                  for value, pivot_value in zip(augmented[row], augmented[column])]
    result = [row[size:] for row in augmented]
    assert multiply(matrix, result) == identity(size)
    return result


def matrix_rank(matrix):
    reduced = [list(map(Fraction, row)) for row in matrix]
    pivot_row = 0
    for column in range(len(reduced[0])):
        pivot = next((row for row in range(pivot_row, len(reduced)) if reduced[row][column]), None)
        if pivot is None:
            continue
        reduced[pivot_row], reduced[pivot] = reduced[pivot], reduced[pivot_row]
        divisor = reduced[pivot_row][column]
        reduced[pivot_row] = [value / divisor for value in reduced[pivot_row]]
        for row in range(pivot_row + 1, len(reduced)):
            factor = reduced[row][column]
            reduced[row] = [value - factor * pivot_value
                            for value, pivot_value in zip(reduced[row], reduced[pivot_row])]
        pivot_row += 1
        if pivot_row == len(reduced):
            break
    return pivot_row


def coupling(amplitude, perturbation, probability, parameter):
    modes = [parameter ** degree for degree in range(len(amplitude))]
    amplitude_reading = apply_matrix(amplitude, probability)
    perturbation_reading = apply_matrix(perturbation, probability)
    numerator = sum(mode * value for mode, value in zip(modes, amplitude_reading))
    denominator = sum(mode * (2 * base + delta)
                      for mode, base, delta in zip(modes, amplitude_reading, perturbation_reading))
    assert denominator > 0
    return numerator / denominator


def check_two_site():
    first_parameter = Polynomial({(1, 0): 1})
    second_parameter = Polynomial({(0, 1): 1})
    denominator = first_parameter + second_parameter
    numerators = [2 * second_parameter - first_parameter, 2 * first_parameter - second_parameter]
    assert sum(numerators, Polynomial(0)) == denominator
    amplitude_numerators = [numerators[0] + 2 * numerators[1], 2 * numerators[0] + numerators[1]]
    assert amplitude_numerators[0] == 3 * first_parameter
    assert amplitude_numerators[1] == 3 * second_parameter
    for row_parameter, amplitude_numerator in zip([first_parameter, second_parameter], amplitude_numerators):
        assert row_parameter * (numerators[0] - numerators[1]) == (second_parameter - first_parameter) * amplitude_numerator
    symbolic_amplitude = [[Polynomial(1), Polynomial(2)], [Polynomial(2), Polynomial(1)]]
    symbolic_second = [[1 + first_parameter, Polynomial(2) - first_parameter],
                       [2 + second_parameter, Polynomial(1) - second_parameter]]
    symbolic_determinants = [symbolic_second[0][first_column] * symbolic_amplitude[1][second_column]
                             - symbolic_second[1][first_column] * symbolic_amplitude[0][second_column]
                             for first_column in range(2) for second_column in range(2)]
    assert symbolic_determinants == [2 * first_parameter - second_parameter,
                                    first_parameter - 2 * second_parameter - 3,
                                    Polynomial(3) - 2 * first_parameter + second_parameter,
                                    2 * second_parameter - first_parameter]
    amplitude = [[Fraction(1), Fraction(2)], [Fraction(2), Fraction(1)]]
    base = [Fraction(1, 2), Fraction(1, 2)]
    count = 0
    for first_index in range(1, 16):
        for second_index in range(1, 16):
            first = Fraction(first_index, 16)
            second = Fraction(second_index, 16)
            if not (first / 2 < second < 2 * first and first != second):
                continue
            probability = [(2 * second - first) / (first + second), (2 * first - second) / (first + second)]
            perturbation = [[first, -first], [second, -second]]
            assert apply_matrix(perturbation, base) == [0, 0]
            assert sum(probability) == 1 and min(probability) > 0 and probability != base
            assert apply_matrix(perturbation, probability) == [(second - first) * value for value in apply_matrix(amplitude, probability)]
            assert min(amplitude[row][column] + perturbation[row][column]
                       for row in range(2) for column in range(2)) > 0
            for parameter in [Fraction(1, 7), Fraction(1, 3), Fraction(2, 3), Fraction(6, 7)]:
                assert coupling(amplitude, perturbation, probability, parameter) == 1 / (2 + second - first)
                assert coupling(amplitude, perturbation, base, parameter) == Fraction(1, 2)
            count += 1
    explicit_perturbation = [[Fraction(1, 2), Fraction(-1, 2)], [Fraction(3, 4), Fraction(-3, 4)]]
    explicit_probability = [Fraction(4, 5), Fraction(1, 5)]
    explicit_second = [[amplitude[row][column] + explicit_perturbation[row][column]
                        for column in range(2)] for row in range(2)]
    assert coupling(amplitude, explicit_perturbation, explicit_probability, Fraction(1, 2)) == Fraction(4, 9)
    determinants = [explicit_second[0][first_column] * amplitude[1][second_column]
                    - explicit_second[1][first_column] * amplitude[0][second_column]
                    for first_column in range(2) for second_column in range(2)]
    assert all(determinants)
    return {'polynomial_identities': 9, 'grid': 'a=i/16,b=j/16; 1<=i,j<=15; a/2<b<2a; a!=b',
            'rational_open_family_points': count, 'explicit_column_determinants': list(map(str, determinants))}


def check_strict_range():
    line_families = 0
    curve_families = 0
    nonbase_distributions = 0
    for modes in range(2, 7):
        for sites in range(modes + 1, modes + 4):
            amplitude = [[Fraction(1 + ((row + 2) * (column + 3) % 7))
                          for column in range(sites)] for row in range(modes)]
            base = [Fraction(1, sites)] * sites
            for target_rank in range(modes + 1):
                perturbation = [[Fraction(0) for column in range(sites)] for row in range(modes)]
                for row in range(target_rank):
                    perturbation[row][row] = Fraction(1, 8)
                    perturbation[row][target_rank] = Fraction(-1, 8)
                assert matrix_rank(perturbation) == target_rank
                assert apply_matrix(perturbation, base) == [0] * modes
                assert min(amplitude[row][column] + perturbation[row][column]
                           for row in range(modes) for column in range(sites)) > 0
                if target_rank < sites - 1:
                    direction = [Fraction(0)] * sites
                    for column in range(target_rank + 1):
                        direction[column] = Fraction(1, target_rank + 1)
                    direction[target_rank + 1] = Fraction(-1)
                    assert sum(direction) == 0 and apply_matrix(perturbation, direction) == [0] * modes
                    candidates = [(Fraction(0), [value + step * change for value, change in zip(base, direction)])
                                  for step in [Fraction(-1, 100 * sites), Fraction(1, 100 * sites)]]
                    line_families += 1
                else:
                    transposed = transpose(perturbation)
                    right_inverse = multiply(transposed, inverse(multiply(perturbation, transposed)))
                    assert multiply(perturbation, right_inverse) == identity(modes)
                    column_sums = [sum(column) for column in transpose(right_inverse)]
                    normalized_inverse = [[value - base[row] * column_sums[column]
                                           for column, value in enumerate(values)]
                                          for row, values in enumerate(right_inverse)]
                    assert multiply(perturbation, normalized_inverse) == identity(modes)
                    assert all(sum(column) == 0 for column in transpose(normalized_inverse))
                    product = multiply(normalized_inverse, amplitude)
                    candidates = []
                    for spectral_value in [Fraction(-1, 10000 * sites), Fraction(1, 10000 * sites)]:
                        system = [[Fraction(row == column) - spectral_value * product[row][column]
                                   for column in range(sites)] for row in range(sites)]
                        candidates.append((spectral_value, apply_matrix(inverse(system), base)))
                    curve_families += 1
                for spectral_value, probability in candidates:
                    assert probability != base and min(probability) > 0 and sum(probability) == 1
                    assert apply_matrix(perturbation, probability) == [spectral_value * value for value in apply_matrix(amplitude, probability)]
                    for parameter in [Fraction(1, 7), Fraction(1, 3), Fraction(2, 3), Fraction(6, 7)]:
                        assert coupling(amplitude, perturbation, probability, parameter) == 1 / (2 + spectral_value)
                    nonbase_distributions += 1
    amplitude = [[Fraction(1)] * 3 for row in range(2)]
    perturbation = [[Fraction(1, 4), 0, Fraction(-1, 4)], [0, Fraction(1, 4), Fraction(-1, 4)]]
    for spectral_value in [Fraction(-1, 8), Fraction(0), Fraction(1, 16)]:
        probability = [(1 + 4 * spectral_value) / 3, (1 + 4 * spectral_value) / 3, (1 - 8 * spectral_value) / 3]
        assert min(probability) > 0 and sum(probability) == 1
        assert apply_matrix(perturbation, probability) == [spectral_value] * 2
        assert coupling(amplitude, perturbation, probability, Fraction(2, 5)) == 1 / (2 + spectral_value)
    return {'dimensions': '2<=N<=6; m=N+1,N+2,N+3; ranks 0,...,N',
            'line_families': line_families, 'curve_families': curve_families,
            'nonbase_distributions': nonbase_distributions, 'three_site_example_parameters': ['-1/8', '0', '1/16']}


def check_square_range():
    checked = 0
    for sites in range(2, 8):
        amplitude = [[Fraction(1 + (row == col)) for col in range(sites)] for row in range(sites)]
        base = [Fraction(1, sites)] * sites
        for expected_count in range(1, sites + 1):
            vectors = [base]
            for index in range(sites - 1):
                direction = [Fraction(int(col == index) - int(col == sites - 1)) for col in range(sites)]
                vectors.append([value + change / (2 * sites) for value, change in zip(base, direction)]
                               if index < expected_count - 1 else direction)
            basis = transpose(vectors)
            basis_inverse = inverse(basis)
            eigenvalues = [Fraction(index, 100 * sites**2) for index in range(sites)]
            diagonal = [[eigenvalues[row] if row == col else Fraction(0)
                         for col in range(sites)] for row in range(sites)]
            perturbation = multiply(amplitude, multiply(multiply(basis, diagonal), basis_inverse))
            assert min(amplitude[row][col] + perturbation[row][col]
                       for row in range(sites) for col in range(sites)) > 0
            assert len(set(eigenvalues)) == sites
            recovered = multiply(inverse(amplitude), perturbation)
            assert multiply(multiply(basis_inverse, recovered), basis) == diagonal
            levels = set()
            for eigenvalue, vector in zip(eigenvalues, vectors):
                if min(vector) > 0:
                    probability = [value / sum(vector) for value in vector]
                    level = 1 / (2 + eigenvalue)
                    assert apply_matrix(perturbation, probability) == [eigenvalue * value for value in apply_matrix(amplitude, probability)]
                    for parameter in [Fraction(1, 7), Fraction(1, 3), Fraction(2, 3), Fraction(6, 7)]:
                        assert coupling(amplitude, perturbation, probability, parameter) == level
                    levels.add(level)
                else:
                    assert min(vector) < 0 < max(vector)
            assert len(levels) == expected_count
            checked += 1
    return {'dimensions': '2<=N=m<=7; k=1,...,m; A=I+11^T; beta=1',
            'rational_count_witnesses': checked}


if __name__ == '__main__':
    print(json.dumps({'two_site': check_two_site(), 'strict_range': check_strict_range(),
                      'square_range': check_square_range(),
                      'arithmetic': 'Exact integers and fractions.Fraction; sparse polynomial coefficients',
                      'coverage': 'Polynomial identities and finite rational examples; arbitrary-parameter arguments are in the note.',
                      'result': 'ALL_CHECKS_OK'}, indent=2, sort_keys=True))
