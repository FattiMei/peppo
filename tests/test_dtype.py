import pytest
from peppo.dsl.core import IntType, Constant


class TestIntType:
    def test_constructor(self):
        with pytest.raises(AssertionError):
            invalid = IntType(-2)

    def test_conversion(self):
        i32 = IntType(32)

        assert(i32.can_represent(10))
        assert(not i32.can_represent(2**40))

    def test_constant_constructor(self):
        dtype = IntType(29)
        zero = dtype(0)

        assert(type(zero) == Constant)
        assert(zero.dtype == dtype)

    def test_equality(self):
        # there could be a case where two types are compared
        # usually the user would only use the global constants
        # i1, i32, i64 that are equal to themselves
        #
        # two integer types are equal if they have the same number
        # of bits
        t1 = IntType(10)
        t2 = IntType(10)

        assert(t1 == t2)

