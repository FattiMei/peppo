from math import log2


class DType:
    def __init__(self):
        pass


class IntType(DType):
    def __init__(self, nbits):
        assert(type(nbits) == int)
        assert(0 < nbits)
        self.nbits = nbits

    def can_represent(self, scalar):
        if type(scalar) == int:
            return True

        return False

    # this is a quality of life method, but introduces a circular dependency...
    def __call__(self, scalar):
        return Constant(self, scalar)


i1  = IntType( 1)
i32 = IntType(32)
i64 = IntType(64)

