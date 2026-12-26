from peppo.dsl.core import DType, Scalar
from peppo.dsl.function import Function
import inspect


class Constexpr:
    """
    This class is just a marker used in type
    annotations when specifying function arguments

    In a declaration like
      ```
      def f(d, strategy: Constexpr):
        ...
      ```

    the `strategy` argument won't be part of the
    compiled function interface, but it's still
    mandatory for the generation of the IR
    """
    pass


def compile(func, *args) -> Function:
    sig = inspect.signature(func)
    formal_args = [p for p in sig.parameters.values()]

    formal_args_count = len(formal_args)
    args_count = len(args)
    if formal_args_count != args_count:
        raise TypeError(
            f'Expected {formal_args_count} arguments, got {args_count}'
        )

    func_obj = Function(
        return_type=None,
        args=[],
        body=None,
        name=func.__name__
    )

    args = list(args)
    for i, (formal_arg, arg) in enumerate(zip(formal_args, args)):
        if formal_arg.annotation == Constexpr:
            # constexpr arguments won't be part of the compiled
            # function interface
            continue

        # arguments that are just types are converted
        # to IR nodes
        assert(isinstance(arg, DType))
        args[i] = Scalar(dtype=arg, shape=None)
        func_obj.args.append(args[i])

    func_obj.body = func(*args)
    # this is incomplete. What if the output is a tensor?
    func_obj.return_type = func_obj.body.dtype

    return func_obj

