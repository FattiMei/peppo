from peppo.dsl.function import Function
from peppo.dsl.core import (
    DType,
    IntType,
    Constant,
    BinOp,
    SelectOp
)

import llvmlite.ir as ir


def peppo_type_to_llvm_type(dtype: DType):
    assert(isinstance(dtype, IntType))
    return ir.IntType(dtype.nbits)


def lower_to_llvm(func: Function, module=None, peppo_to_llvm_map={}):
    if module is None:
        module = ir.Module()

    # function definition
    ftype = ir.FunctionType(
        peppo_type_to_llvm_type(func.return_type),
        (
            peppo_type_to_llvm_type(arg.dtype)
            for arg in func.args
        )
    )
    llvm_func = ir.Function(module, ftype, name=func.name)
    peppo_to_llvm_map[func] = llvm_func

    # every argument is converted to an llvm argument
    for (llvm_arg, peppo_arg) in zip(llvm_func.args, func.args):
        peppo_to_llvm_map[peppo_arg] = llvm_arg

        if peppo_arg.name is not None:
            llvm_arg.name = peppo_arg.name

    entry_block = llvm_func.append_basic_block(name='entry')
    builder = ir.IRBuilder(entry_block)
    res = lower_to_llvm_helper(func.body, builder, peppo_to_llvm_map)
    builder.ret(res)

    return module


def lower_to_llvm_helper(value, builder, peppo_to_llvm_map):
    res = None

    if value in peppo_to_llvm_map:
        return peppo_to_llvm_map[value]

    if isinstance(value, BinOp):
        x = lower_to_llvm_helper(value.x, builder, peppo_to_llvm_map)
        y = lower_to_llvm_helper(value.y, builder, peppo_to_llvm_map)

        match value.op_type:
            case BinOp.OpType.ADD:
                res = builder.add(x,y)
            case BinOp.OpType.OR:
                res = builder.or_(x,y)
            case BinOp.OpType.EQ:
                res = builder.icmp_signed('==', x, y)
            case _:
                assert(False)

    elif isinstance(value, SelectOp):
        cond  = lower_to_llvm_helper(value.cond,  builder, peppo_to_llvm_map)
        left  = lower_to_llvm_helper(value.left,  builder, peppo_to_llvm_map)
        right = lower_to_llvm_helper(value.right, builder, peppo_to_llvm_map)
        res   = builder.select(cond, left, right)

    elif isinstance(value, Constant):
        res = ir.Constant(
            peppo_type_to_llvm_type(value.dtype),
            value.data
        )
    else:
        assert(False)

    assert(res is not None)

    peppo_to_llvm_map[value] = res
    return res
