from peppo.dsl.core import DType, Scalar


class Function:
    def __init__(self, return_type: DType, args, body, name):
        self.return_type = return_type
        self.args = args
        self.body = body
        self.name = name

    def __call__(self, *args):
        """
        Returns a FunctionCall object, performs type checking
        """
        pass

