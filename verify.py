"""Reconstruct the five-valent transition in an unnormalized monomial basis."""

from collections import defaultdict
from fractions import Fraction as Rat
from itertools import combinations, product
from math import comb, prod, isqrt
from pathlib import Path
import json


INITIAL = (1, 1, 1, 1, 4)
FINAL = (1, 2, 0, 1, 4)
TANGENTS = ((1, 0, 0), (0, 1, 0), (0, 0, -1), (-1, -1, 1), (1, 2, 3))
SIGNS = (-1, 1)


def orientation(first, second, third):
    left, middle, right = (TANGENTS[index] for index in (first, second, third))
    det = sum(left[row] * (middle[row-2] * right[row-1] - middle[row-1] * right[row-2])
              for row in range(3))
    return (det > 0) - (det < 0)


def shift(state, leg, amount):
    return state[:leg] + (state[leg] + amount,) + state[leg+1:]


def singlet(degrees):
    return {powers + (4-sum(powers),): (-1)**sum(powers) *
            prod(comb(degree, power) for degree, power in zip(degrees, powers))
            for powers in product(*(range(degree+1) for degree in degrees[:4]))}


def dual(degrees, leg, branch, aux):
    result = {}
    for state, value in singlet(degrees).items():
        if branch == 1:
            result[shift(state, leg, int(aux < 0))] = aux * value
        else:
            count = state[leg] if aux > 0 else degrees[leg] - state[leg]
            if count:
                result[shift(state, leg, -int(aux > 0))] = count * value
    return result


def loop(vector, row, col):
    result = defaultdict(int)
    for state, value in vector.items():
        spin = 2*state[2] - 1
        for required, added in ((col, row), (-row, -col)):
            if spin == required:
                target = state[:1] + (state[1] + int(added > 0), 0) + state[3:]
                result[target] -= col * spin * value
    return result


def grasp(degrees, vector):
    result = defaultdict(int)
    for triple in combinations(range(5), 3):
        sign = orientation(*triple)
        for offset in range(3):
            axis, up, down = triple[offset:] + triple[:offset]
            for state, value in vector.items():
                weight = sign * (2*state[axis] - degrees[axis]) * value
                for first, second, factor in ((up, down, weight), (down, up, -weight)):
                    term = factor * (degrees[first]-state[first]) * state[second]
                    if term:
                        result[shift(shift(state, first, 1), second, -1)] += term
    return {state: value for state, value in result.items() if value}


def powers(degrees, vector):
    vectors = [vector]
    for step in range(2):
        image = grasp(degrees, grasp(degrees, vectors[-1]))
        vectors.append({state: -value for state, value in image.items()})
    return vectors


def recurrence(vectors):
    rows = [tuple(vector.get(key, 0) for vector in vectors)
            for key in set().union(*vectors)]
    if not vectors[1]:
        return 0, 0
    base, image, square = next(row for row in rows if row[1])
    for other, first, second in rows:
        det = other*image - base*first
        if det:
            trace = Rat(other*square - base*second, det)
            norm = Rat(first*square - image*second, det)
            break
    else:
        trace, norm = Rat(square, image), 0
    if any(second != trace*first - norm*other for other, first, second in rows):
        raise ArithmeticError('quadratic relation failed')
    return trace, norm


def pairing(degrees, left, right):
    return sum(Rat(value * right.get(state, 0),
                   prod(comb(degree, power) for degree, power in zip(degrees, state)))
               for state, value in left.items())


def block(leg, branch, side):
    before, after = (shift(degrees, leg, branch) for degrees in (INITIAL, FINAL))
    ket = {aux: powers(before, dual(INITIAL, leg, branch, aux)) for aux in SIGNS}
    bra = {aux: powers(after, dual(FINAL, leg, branch, aux)) for aux in SIGNS}
    relations = {recurrence(chain) for chain in (ket, bra)[side].values()}
    if len(relations) != 1:
        raise ArithmeticError('incompatible spin components')
    degree = INITIAL[leg]
    scale = Rat(orientation(1, 2, leg), 5 * (degree*(degree+1) if branch < 0 else 1))
    moments = [scale * sum(pairing(after, bra[col][order*side],
                                  loop(ket[row][order*(1-side)], row, col))
                           for row, col in product(SIGNS, repeat=2)) for order in range(3)]
    return relations.pop(), moments


def coordinates(*entries):
    return tuple((radical, value.numerator, value.denominator)
                 for radical, value in entries if value)


def expansion():
    combined = defaultdict(lambda: defaultdict(Rat))
    for args in product((0, 3, 4), SIGNS, range(2)):
        (trace, norm), (mass, first, second) = block(*args)
        if second != trace*first - norm*mass:
            raise ArithmeticError('inconsistent moment')
        if not trace:
            continue
        if not norm:
            combined[coordinates((1, trace/16))][1] += first/trace
            continue
        delta = trace**2 - 4*norm
        if delta.denominator != 1 or not (trace > 0 and norm > 0 and delta > 0):
            raise ArithmeticError('unexpected spectrum')
        factor = next(divisor for divisor in range(isqrt(delta.numerator), 0, -1)
                      if delta.numerator % (divisor**2) == 0)
        radical = delta.numerator // factor**2
        if radical == 1:
            raise ArithmeticError('expected irrational gap')
        for sign in SIGNS:
            root = coordinates((1, trace/32), (radical, Rat(sign*factor, 32)))
            combined[root][1] += mass/2
            combined[root][radical] += sign*(first - trace*mass/2)/(factor*radical)
    return {'graph': 'five', 'terms': [
        {'eigenvalue': root, 'coefficient': coordinates(*sorted(values.items()))}
        for root, values in sorted(combined.items()) if any(values.values())]}


def bounds(entries):
    scale = 10**24
    low = high = Rat(0)
    for radical, numerator, denominator in entries:
        floor = isqrt(radical * scale**2)
        unit = Rat(numerator, denominator*scale)
        low += unit * (floor + (unit < 0))
        high += unit * (floor + (unit > 0))
    return low, high


def verify():
    certificate = Path(__file__).resolve().parent / 'submission' / 'transition.json'
    expected = expansion()
    payload = certificate.read_bytes()
    canonical = json.dumps(expected, separators=(',', ':')).replace('},{', '},\n{') + '\n'
    if len(payload) > 8192 or payload != canonical.encode('ascii'):
        raise ValueError('certificate differs from the reconstructed canonical file')
    low, high = enclosure(expected)
    lower = Rat(-1825148265736307, 10**15)
    upper = Rat(-1825148265736306, 10**15)
    if not lower < low <= high < upper:
        raise ArithmeticError('amplitude enclosure failed')
    print('Verified 7 spectral terms; -1.825148265736307 < A < -1.825148265736306')


def enclosure(data):
    scale = 10**18
    low = high = Rat(0)
    for term in data['terms']:
        left, right = bounds(term['eigenvalue'])
        if left <= 0:
            raise ArithmeticError('nonpositive eigenvalue')
        volumes = [Rat(isqrt(isqrt(int(endpoint * scale**4))) + index, scale)
                   for index, endpoint in enumerate((left, right))]
        products = [value*volume for value in bounds(term['coefficient']) for volume in volumes]
        low += min(products)
        high += max(products)
    return low, high


if __name__ == '__main__':
    verify()
