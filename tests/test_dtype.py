import pytest
from peppo.dsl.dtypes import IntType


class TestIntType:
    def test_constructor(self):
        with pytest.raises(AssertionError):
            invalid = IntType(-2)

    def test_conversion(self):
        i32 = IntType(32)

        assert(i32.can_represent(10))
        assert(not i32.can_represent(2**40))

