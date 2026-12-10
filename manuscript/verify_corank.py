from fractions import Fraction
from itertools import product


def column_matrix(columns):
    return [list(row) for row in zip(*columns)]


def apply(matrix, vector):
    return [sum(left * right for left, right in zip(row, vector)) for row in matrix]


def determinant(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    value = Fraction(1)
    for index in range(len(rows)):
        pivot = next((other for other in range(index, len(rows)) if rows[other][index]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != index:
            rows[index], rows[pivot] = rows[pivot], rows[index]
            value = -value
        diagonal = rows[index][index]
        value *= diagonal
        for other in range(index + 1, len(rows)):
            ratio = rows[other][index] / diagonal
            rows[other] = [entry - ratio * pivot_entry for entry, pivot_entry in zip(rows[other], rows[index])]
    return value


def product_of(values):
    result = Fraction(1)
    for value in values:
        result *= value
    return result


def verify_two_sites():
    base = [[1, 2], [2, 1]]
    first, second = Fraction(1, 2), Fraction(3, 4)
    perturbation = [[first, -first], [second, -second]]
    probability = [(2 * second - first) / (first + second), (2 * first - second) / (first + second)]
    assert probability == [Fraction(4, 5), Fraction(1, 5)]
    assert apply(perturbation, probability) == [(second - first) * entry for entry in apply(base, probability)]
    assert 1 / (2 + second - first) == Fraction(4, 9)
    changed = [[left + right for left, right in zip(row, delta)] for row, delta in zip(base, perturbation)]
    assert all(entry > 0 for row in changed for entry in row)
    assert [determinant(column_matrix([list(zip(*changed))[first], list(zip(*base))[second]]))
            for first, second in product(range(2), repeat=2)] == [Fraction(1, 4), -4, Fraction(11, 4), 1]


def verify_corank_one(size, count):
    units = [[int(row == col) for row in range(size)] for col in range(size)]
    base = [[1 + int(row == col and row < size - 2) for col in range(size)] for row in range(size)]
    prescribed = [Fraction(1, size)] * size
    kernel = [left - right for left, right in zip(units[-2], units[-1])]
    domain = [prescribed]
    for column in range(size - 2):
        difference = [left - right for left, right in zip(units[column], units[-1])]
        domain.append([p + Fraction(1, 2 * size) * h for p, h in zip(prescribed, difference)] if column < count - 1 else difference)
    images = [apply(base, vector) for vector in domain] + [units[-1]]
    scale = Fraction(1, 100 * size**3)
    shifts = [offset * scale for offset in range(size - 1)]
    domain.append(kernel)
    basis_det = determinant(column_matrix(domain))
    assert basis_det and determinant(column_matrix(images)) and apply(base, kernel) == [0] * size
    d_columns = [[shift * entry for entry in image] for shift, image in zip(shifts, images)] + [[scale * entry for entry in images[-1]]]
    assert d_columns[0] == [0] * size and d_columns[-1][-2] != d_columns[-1][-1]
    assert sum(all(entry > 0 for entry in vector) for vector in domain) == count
    assert all(all(entry > 0 for entry in vector) or min(vector) < 0 < max(vector) for vector in domain)
    for row in range(size):
        for column in range(size):
            replaced = column_matrix(domain)
            replaced[column] = [image[row] for image in d_columns]
            assert base[row][column] + determinant(replaced) / basis_det > 0
    for parameter in shifts + [-scale, size * scale]:
        pencil_columns = [[d_value - parameter * a_value for d_value, a_value in zip(image, apply(base, vector))]
                          for image, vector in zip(d_columns, domain)]
        expected = determinant(column_matrix(images)) * scale * product_of(shift - parameter for shift in shifts)
        assert determinant(column_matrix(pencil_columns)) == expected


def verify_exceptional_controls():
    base3 = [[2, 1, 1], [1, 1, 1], [1, 1, 1]]
    prescribed = [Fraction(1, 3)] * 3
    x2, kernel, outside = [1, 0, -1], [0, 1, -1], [0, 0, 1]
    scale = Fraction(1, 64)
    image2 = apply(base3, x2)
    domain = column_matrix([prescribed, x2, kernel])
    basis_det = determinant(domain)
    assert basis_det and apply(base3, kernel) == [0] * 3
    image_det = determinant(column_matrix([apply(base3, prescribed), image2, outside]))
    assert image_det and image2[1] == image2[2] and any(image2)
    d_columns = [[0] * 3, [scale * entry for entry in outside], [scale * entry for entry in image2]]
    for row in range(3):
        for column in range(3):
            replaced = [row_entries.copy() for row_entries in domain]
            replaced[column] = [image[row] for image in d_columns]
            assert base3[row][column] + determinant(replaced) / basis_det > 0
    for parameter in [-1, 0, 1]:
        pencil_columns = [[d_value - parameter * a_value for d_value, a_value in zip(image, apply(base3, vector))]
                          for image, vector in zip(d_columns, [prescribed, x2, kernel])]
        assert determinant(column_matrix(pencil_columns)) == image_det * parameter * scale**2
    for first in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)]:
        probability = [first, 1 - first]
        base = [[1, 1], [1, 1]]
        perturbation = [[Fraction(1, 2), Fraction(-1, 2)]] * 2
        assert apply(perturbation, probability) == [(first - Fraction(1, 2)) * entry for entry in apply(base, probability)]


if __name__ == '__main__':
    verify_two_sites()
    verify_exceptional_controls()
    for size in range(2, 8):
        for count in range(1, size):
            verify_corank_one(size, count)
    print('Exact rational checks: two-site counterexample, exceptional controls, and all 21 corank-one counts for m=2 through 7.')
