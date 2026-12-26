# this file defines the basic classes for building an expression
# tree in the PEPPO dsl
#
# to remove circular imports I had to put every class in one big file


import math
from enum import Enum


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
            if scalar == 0:
                return True # zero is always representable
            else:
                required_bits = math.ceil(math.log2(abs(scalar)))
                return self.nbits >= required_bits

        return False

    def __eq__(self, other):
        if type(other) != IntType:
            return False

        return self.nbits == other.nbits


    # this is a quality of life method
    def __call__(self, scalar):
        return Constant(self, scalar)


i1  = IntType( 1)
i32 = IntType(32)
i64 = IntType(64)


class Scalar:
    def __init__(self, dtype, shape):
        self.dtype = dtype
        self.shape = shape
        self.name = None

    # arithmetic
    def __add__   (self, x): return BinOp(self, x, BinOp.OpType.ADD)
    def __radd__  (self, x): return BinOp(self, x, BinOp.OpType.ADD)
    def __sub__   (self, x): return BinOp(self, x, BinOp.OpType.SUB)
    def __rsub__  (self, x): return BinOp(self, x, BinOp.OpType.SUB)
    def __mul__   (self, x): return BinOp(self, x, BinOp.OpType.MUL)
    def __rmul__  (self, x): return BinOp(self, x, BinOp.OpType.MUL)
    def __mod__   (self, x): return BinOp(self, x, BinOp.OpType.MOD)

    # bitwise
    def __and__   (self, x): return BinOp(self, x, BinOp.OpType.AND)
    def __or__    (self, x): return BinOp(self, x, BinOp.OpType.OR)
    def __xor__   (self, x): return BinOp(self, x, BinOp.OpType.XOR)
    def __lshift__(self, x): return BinOp(self, x, BinOp.OpType.LSHIFT)
    def __rshift__(self, x): return BinOp(self, x, BinOp.OpType.RSHIFT)

    # comparison operators
    def __ne__    (self, x): return BinOp(self, x, BinOp.OpType.NE)
    def __eq__    (self, x): return BinOp(self, x, BinOp.OpType.EQ)
    def __ge__    (self, x): return BinOp(self, x, BinOp.OpType.GE)
    def __gt__    (self, x): return BinOp(self, x, BinOp.OpType.GT)
    def __le__    (self, x): return BinOp(self, x, BinOp.OpType.LE)
    def __lt__    (self, x): return BinOp(self, x, BinOp.OpType.LT)

    def __hash__(self):
        return hash(id(self))


class BinOp(Scalar):
    """
    This class inherits from Scalar, so it supports the operator overloadings
    This class is responsible of dtype and shape deduction
    """

    class OpType(Enum):
        # arithmetic
        ADD      = 0
        SUB      = 1
        MUL      = 2
        FLOORDIV = 3
        MOD      = 4
        POW      = 5

        # bitwise
        AND      = 6
        OR       = 7
        XOR      = 8
        LSHIFT   = 9
        RSHIFT   = 10

        # comparison
        NE       = 11
        EQ       = 12
        GE       = 13
        GT       = 14
        LE       = 15
        LT       = 16

        def is_comparison(self):
            return self.NE.value <= self.value <= self.LT.value

    def __init__(self, x, y, op_type):
        assert(isinstance(x, Scalar))

        if isinstance(y, Scalar):
            # don't allow implicit casts
            if x.dtype != y.dtype:
                raise TypeError
        else:
            # except when the right operand is a constant
            y = Constant(x.dtype, y)

        self.x = x
        self.y = y
        self.dtype = i1 if op_type.is_comparison() else x.dtype
        self.op_type = op_type


class SelectOp(Scalar):
    def __init__(self, cond, left, right):
        self.cond = cond
        self.left = left
        self.right = right

        assert(left.dtype == right.dtype)
        self.dtype = left.dtype


def select(cond, left, right):
    # perform constant folding directly in here
    if type(cond) == bool:
        return left if cond else right

    assert(cond.dtype == i1)
    assert(left.dtype == right.dtype)
    assert(left.shape == right.shape)

    return SelectOp(cond, left, right)


class Constant(Scalar):
    """
    This class represents numeric constants

    Constants are already IR nodes, so they support the
    operators overloads

    To construct a Constant from a value, `dtype` is needed.
    `data` must contain values convertible to `dtype`

    For now only integer scalars are supported
    """
    def __init__(self, dtype: DType, data):
        if not dtype.can_represent(data):
            raise ValueError(f"{dtype} can't represent {data}")

        super().__init__(dtype, shape=None)
        self.data = data

