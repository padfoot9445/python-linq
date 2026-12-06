from mutmut.mutation.trampoline import MutantDict
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated

from ._sentinels import DROP as DROP
from ._sentinels import FilterMapDrop as FilterMapDrop
from .control_flow import ControlFlow as ControlFlow
from .control_flow import ControlFlowNestedState as ControlFlowNestedState
from .enumerable import Enumerable as Enumerable
from .parity_enumerable import (
    AdvanceByResult as AdvanceByResult,
)
from .parity_enumerable import (
    NextChunkResult as NextChunkResult,
)
from .parity_enumerable import (
    Ordering as Ordering,
)
from .take_enumerable import TakeEnumerableException as TakeEnumerableException
from .take_enumerable import TakeEnumerableExceptionCase as TakeEnumerableExceptionCase


def identity[T](x: T) -> T:
    return x
