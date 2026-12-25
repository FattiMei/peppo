import pytest
from peppo.dsl.dtypes import IntType
from peppo.dsl.constant import Constant


class TestConstant:
    def test_constant(self):
        dtype = IntType(32)

        c0 = Constant(dtype, 0)
        c1 = Constant(dtype, 1)
        sum = c0 + c1

    def test_constant_too_big(self):
        with pytest.raises(ValueError):
            c = Constant(IntType(4), 30)
