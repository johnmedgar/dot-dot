from collections.abc import Iterator, Mapping, MutableMapping
from typing import Any


def _wrap(value: Any) -> Any:
    """Recursively convert dicts (also inside lists) into `DotDot` objects."""
    if isinstance(value, Mapping):
        return DotDot(value)
    if isinstance(value, list):
        return [_wrap(item) for item in value]
    return value


class DotDot(MutableMapping[str, Any]):
    """A dict-like object that also exposes its keys as attributes.

    Both `data["name"]` and `data.name` can be used to get, set and delete values.
    Nested mappings are converted to `DotDot` objects, so `data.a.b` works.
    Real attributes and methods (e.g. `items`) take precedence over keys with the
    same name for attribute access; use `data["items"]` to reach such keys.
    """

    __slots__ = ("_data",)

    _data: dict[str, Any]

    def __init__(
        self, mapping: Mapping[str, Any] | None = None, /, **kwargs: Any
    ) -> None:
        object.__setattr__(self, "_data", {})
        self.update(mapping or {}, **kwargs)

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self._data[key] = _wrap(value)

    def __delitem__(self, key: str) -> None:
        del self._data[key]

    def __iter__(self) -> Iterator[str]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def __getattr__(self, name: str) -> Any:
        # Only called when normal attribute lookup fails.
        try:
            return self._data[name]
        except KeyError:
            raise AttributeError(name) from None

    def __setattr__(self, name: str, value: Any) -> None:
        self[name] = value

    def __delattr__(self, name: str) -> None:
        try:
            del self[name]
        except KeyError:
            raise AttributeError(name) from None

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._data!r})"

    def to_dict(self) -> dict[str, Any]:
        """Return a plain `dict` copy, converting nested `DotDot` objects too."""
        return {key: _unwrap(value) for key, value in self._data.items()}


def _unwrap(value: Any) -> Any:
    """Inverse of `_wrap`: convert `DotDot` objects back to plain dicts."""
    if isinstance(value, DotDot):
        return value.to_dict()
    if isinstance(value, list):
        return [_unwrap(item) for item in value]
    return value
