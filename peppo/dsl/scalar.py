from enum import Enum
from peppo.dsl.dtypes import DType
from peppo.dsl.constant import Constant


class Scalar:
    def __init__(self, dtype: DType, shape = None):
        self.dtype = dtype
        self.shape = shape

    # arithmetic
    def __add__   (self, x): return BinOp(self, x, OpType.ADD)
    def __radd__  (self, x): return BinOp(self, x, OpType.ADD)
    def __sub__   (self, x): return BinOp(self, x, OpType.SUB)
    def __rsub__  (self, x): return BinOp(self, x, OpType.SUB)
    def __mul__   (self, x): return BinOp(self, x, OpType.MUL)
    def __rmul__  (self, x): return BinOp(self, x, OpType.MUL)
    def __mod__   (self, x): return BinOp(self, x, OpType.MOD)

    # bitwise
    def __and__   (self, x): return BinOp(self, x, OpType.AND)
    def __or__    (self, x): return BinOp(self, x, OpType.OR)
    def __xor__   (self, x): return BinOp(self, x, OpType.XOR)
    def __lshift__(self, x): return BinOp(self, x, OpType.LSHIFT)
    def __rshift__(self, x): return BinOp(self, x, OpType.RSHIFT)

    # comparison operators
    def __ne__    (self, x): return BinOp(self, x, OpType.NE)
    def __eq__    (self, x): return BinOp(self, x, OpType.EQ)
    def __ge__    (self, x): return BinOp(self, x, OpType.GE)
    def __gt__    (self, x): return BinOp(self, x, OpType.GT)
    def __le__    (self, x): return BinOp(self, x, OpType.LE)
    def __lt__    (self, x): return BinOp(self, x, OpType.LT)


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


_COMPARISON_OPS = [
    OpType.NE,
    OpType.EQ,
    OpType.GE,
    OpType.GT,
    OpType.LE,
    OpType.LT,
]


class BinOp(Scalar):
    """
    This class inherits from Scalar, so it supports the operator overloadings
    This class is responsible of dtype and shape deduction
    """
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
        self.dtype = i1 if op_type in _COMPARISON_OPS else x.dtype
        self.op_type = op_type

