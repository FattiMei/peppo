from peppo.dsl.scalar import Scalar
from peppo.dsl.dtypes import DType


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

