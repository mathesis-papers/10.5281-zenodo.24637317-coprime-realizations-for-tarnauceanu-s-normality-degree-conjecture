"""Enumerate subgroups and test normality in selected finite examples."""

from collections import deque
from fractions import Fraction
from itertools import product


def counts(prime, complement_prime, exponent, action):
    modulus = complement_prime**exponent
    elements = tuple(product(range(prime), range(modulus)))
    identity = (0, 0)
    powers = tuple(pow(action, index, prime) for index in range(modulus))
    assert pow(action, modulus, prime) == 1

    def multiply(left, right):
        return (
            (left[0] + powers[left[1]] * right[0]) % prime,
            (left[1] + right[1]) % modulus,
        )

    def inverse(element):
        index = -element[1] % modulus
        return (-powers[index] * element[0] % prime, index)

    def generated(generators):
        seen = {identity}
        pending = deque([identity])
        while pending:
            current = pending.popleft()
            for generator in generators:
                candidate = multiply(current, generator)
                if candidate not in seen:
                    seen.add(candidate)
                    pending.append(candidate)
        return frozenset(seen)

    trivial = frozenset({identity})
    pending = deque([(trivial, ())])
    subgroups = {trivial}
    while pending:
        subgroup, generators = pending.popleft()
        for element in elements:
            if element not in subgroup:
                extended = (*generators, element)
                candidate = generated(extended)
                if candidate not in subgroups:
                    subgroups.add(candidate)
                    pending.append((candidate, extended))

    ambient_generators = ((1, 0), (0, 1))
    conjugations = [
        {element: multiply(multiply(generator, element), inverse(generator))
         for element in elements}
        for generator in ambient_generators
    ]
    normals = [subgroup for subgroup in subgroups
               if all(conjugation[element] in subgroup
                      for conjugation in conjugations for element in subgroup)]
    return len(normals), len(subgroups)


def main():
    examples = [(3, 2, 1, 2, 1), (3, 2, 2, 2, 1), (5, 2, 2, 2, 2),
                (5, 2, 3, 2, 2), (5, 2, 5, 2, 2), (7, 2, 3, 6, 1),
                (17, 2, 3, 2, 3), (17, 2, 4, 3, 4), (7, 3, 1, 2, 1),
                (7, 3, 2, 2, 1), (19, 3, 2, 4, 2), (11, 5, 1, 3, 1)]
    print('p  ell  B  r  t  |G|  |N(G)|  |L(G)|  ndeg(G)')
    for prime, complement_prime, exponent, action, order_exponent in examples:
        order = complement_prime**order_exponent
        assert pow(action, order, prime) == 1
        assert pow(action, order // complement_prime, prime) != 1
        normal, total = counts(prime, complement_prime, exponent, action)
        expected = 2 * exponent - order_exponent + 2
        assert (normal, total) == (expected, expected + prime * order_exponent)
        print(prime, complement_prime, exponent, action, order_exponent,
              prime * complement_prime**exponent,
              normal, total, Fraction(normal, total), sep='  ')


if __name__ == '__main__':
    main()
