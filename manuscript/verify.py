"""Exact polynomial identities and finite rational controls for the note."""
import json
import verify_head as head
import verify_corank as corank


def main():
    result = {
        'two_site': head.check_two_site(),
        'strict_range': head.check_strict_range(),
        'square_range': head.check_square_range(),
        'arithmetic': 'Exact integers and fractions.Fraction; sparse polynomial coefficients',
        'coverage': 'Polynomial identities and finite rational examples; arbitrary-parameter arguments are in the note.',
    }
    corank.verify_two_sites()
    corank.verify_exceptional_controls()
    count = 0
    for size in range(2, 8):
        for expected in range(1, size):
            corank.verify_corank_one(size, expected)
            count += 1
    result['corank_one'] = {
        'dimensions': '2<=N=m<=7; k=1,...,m-1; A=11^T+diag(1,...,1,0,0); beta=1',
        'rational_count_witnesses': count,
        'exceptional_controls': 'The corank-one m=3 unique finite-root example and four rational points of the m=2 varying-level simplex.',
    }
    result['result'] = 'ALL_CHECKS_OK'
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
