LUT = [d**d if d > 0 else 0 for d in range(10)]


def readless_lut(d, reduction_strategy):
    xs = [
        select(d==i, LUT[i], 0)
        for i in range(10)
    ]

    return reduction_strategy(xs, Or)


def compute_lut(d):
    acc = 1
    exp = d
    squares = d

    for i in range(4):
        term = select(exp&1, squares, 1)

        acc = acc * term
        exp = exp >> 1
        squares = squares * squares

    return select(d==0, 0, acc)


if __name__ == '__main__':
    readless_lut_serial   = peppo.compile(readless_lut, serial_reduction, name='readless_lut_serial')
    readless_lut_parallel = peppo.compile(readless_lut,   tree_reduction, name='readless_lut_parallel')

