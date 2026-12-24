from peppo.scalar import Scalar


class Function:
    name: str
    args: tuple["dtype"]
    return_type: "dtype"

    def __call__(self, *args):
        """
        Returns a FunctionCall IR object
        """
        pass

    def lower_to_llvm(self):
        pass


def compile(func) -> Function:
    pass
