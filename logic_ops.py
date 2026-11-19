import importlib
import sys
import traceback


# Steps 2-3: built using comparisons only (no Python and / or / not)
def my_and(a, b):
    return (a, b) == (True, True)


def my_or(a, b):
    return (a, b) != (False, False)


def my_not(a):
    return a == False


def my_implies(a, b):
    return (a, b) != (True, False)


# Step 5: evaluate nested tuples using only the functions above
def evaluate(expr):
    if isinstance(expr, bool):
        return expr

    op = expr[0]
    if op == 'not':
        return my_not(evaluate(expr[1]))

    left = evaluate(expr[1])
    right = evaluate(expr[2])

    if op == 'and':
        return my_and(left, right)
    if op == 'or':
        return my_or(left, right)
    if op == 'implies':
        return my_implies(left, right)

    raise ValueError(f'unknown operator: {op!r}')


if __name__ == '__main__':
    # Step 6: load parameters via importlib because of the hyphen in the filename
    params = importlib.import_module('IT405_A01_2310115-2')
    expr_param = params.EXPR
    expr_text_param = params.EXPR_TEXT

    print('STEP 1 - Python version:', sys.version.split()[0])
    print()

    print('STEP 4 - Truth tables for all combinations:')
    for a in (True, False):
        print(f'my_not({a}) = {my_not(a)}')

    for name, fn in (('my_and', my_and), ('my_or', my_or), ('my_implies', my_implies)):
        for a in (True, False):
            for b in (True, False):
                print(f'{name}({a}, {b}) = {fn(a, b)}')
    print()

    print('STEP 6 - Six test expressions (6th is EXPR from IT405_A01_2310115-2.py):')
    six_tests = [
        (('and', True, ('not', False)), True),
        (('or', False, False), False),
        (('implies', True, False), False),
        (('implies', False, False), True),
        (('not', ('and', True, ('or', False, True))), False),
        (expr_param, False),
    ]
    for test_expr, expected in six_tests:
        actual = evaluate(test_expr)
        status = 'OK' if actual == expected else 'DIFFERENT'
        print(f'evaluate({test_expr}) = {actual} (by hand: {expected}) -> {status}')
    print('EXPR_TEXT:', expr_text_param)
    print()

    print('STEP 7 - ("or", True, ("and", 1/0, False)):')
    try:
        bad_expr = ('or', True, ('and', 1 / 0, False))
        print('evaluate ->', evaluate(bad_expr))
    except ZeroDivisionError:
        print('Exact error reported by Python:')
        print(traceback.format_exc().strip())