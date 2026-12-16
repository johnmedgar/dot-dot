# Dot.Dot
[![Tests](https://github.com/johnmedgar/dot-dot/actions/workflows/tests.yml/badge.svg)](https://github.com/johnmedgar/dot-dot/actions/workflows/tests.yml)

`DotDot` is a dict-like object that exposes its keys as attributes for access and assignment.

```python
from dotdot import DotDot

# Instantiate from keyword arguments
dot_dict = DotDot(a=1, b=2)

# Or, from a dict
dot_dict = DotDot({"a":1, "b":2})

# Provides attribute or dict-like access
dot_dict.a
dot_dict["b"]
dot_dict.c = "three"
dot_dict["d"] = "four"

# Supports nesting
dot_dict = DotDot({"a": {"b": "c"}})
dot_dict.a.b
dot_dict["a"]["b"] = "new"

# And, is iterable
for key, value in dot_dict.items():
    print(key, value)
```
## Installation

Requires `Python >= 3.11`.

```bash
# Using uv
uv add dot-dot-dict
# Or pip
pip install dot-dot-dict
```

The package is installed as `dot-dot-dict` but imported as `dotdot`.

## License
This project is licensed under the GNU General Public License v3.0.