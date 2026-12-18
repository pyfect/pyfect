"""
Pipe utility for composing effects in a readable way.

Inspired by Effect TS pipe function.
"""

from collections.abc import Callable
from typing import Any, overload


# Overloads for type safety with different numbers of functions
@overload
def pipe[A](value: A, /) -> A: ...


@overload
def pipe[A, B](value: A, f1: Callable[[A], B], /) -> B: ...


@overload
def pipe[A, B, C](value: A, f1: Callable[[A], B], f2: Callable[[B], C], /) -> C: ...


@overload
def pipe[A, B, C, D](
    value: A, f1: Callable[[A], B], f2: Callable[[B], C], f3: Callable[[C], D], /
) -> D: ...


@overload
def pipe[A, B, C, D, E](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    /,
) -> E: ...


@overload
def pipe[A, B, C, D, E, F](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    /,
) -> F: ...


@overload
def pipe[A, B, C, D, E, F, G](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    /,
) -> G: ...


@overload
def pipe[A, B, C, D, E, F, G, H](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    /,
) -> H: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    /,
) -> I: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    /,
) -> J: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J, K](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    f10: Callable[[J], K],
    /,
) -> K: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J, K, L](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    f10: Callable[[J], K],
    f11: Callable[[K], L],
    /,
) -> L: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J, K, L, M](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    f10: Callable[[J], K],
    f11: Callable[[K], L],
    f12: Callable[[L], M],
    /,
) -> M: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J, K, L, M, N](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    f10: Callable[[J], K],
    f11: Callable[[K], L],
    f12: Callable[[L], M],
    f13: Callable[[M], N],
    /,
) -> N: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J, K, L, M, N, O](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    f10: Callable[[J], K],
    f11: Callable[[K], L],
    f12: Callable[[L], M],
    f13: Callable[[M], N],
    f14: Callable[[N], O],
    /,
) -> O: ...


@overload
def pipe[A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P](
    value: A,
    f1: Callable[[A], B],
    f2: Callable[[B], C],
    f3: Callable[[C], D],
    f4: Callable[[D], E],
    f5: Callable[[E], F],
    f6: Callable[[F], G],
    f7: Callable[[G], H],
    f8: Callable[[H], I],
    f9: Callable[[I], J],
    f10: Callable[[J], K],
    f11: Callable[[K], L],
    f12: Callable[[L], M],
    f13: Callable[[M], N],
    f14: Callable[[N], O],
    f15: Callable[[O], P],
    /,
) -> P: ...


def pipe(value: object, *fns: Callable[..., Any]) -> object:
    """
    Compose functions left-to-right, passing the result of each to the next.

    This allows for readable effect composition similar to method chaining
    but using pure functions.

    Example:
        ```python
        from pyfect import effect, pipe
        result = pipe(
            effect.succeed(10),
            effect.tap(lambda x: effect.sync(lambda: print(f"Value: {x}"))),
        )
        ```

    Args:
        value: The initial value
        *fns: Functions to apply in sequence

    Returns:
        The result of applying all functions in sequence
    """
    result = value
    for f in fns:
        result = f(result)
    return result


__all__ = ["pipe"]
