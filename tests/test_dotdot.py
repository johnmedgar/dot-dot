import pytest

from dotdot import DotDot


def test_item_and_attribute_access() -> None:
    data = DotDot({"name": "a"})
    assert data["name"] == "a"
    assert data.name == "a"


def test_set_via_item_and_attribute() -> None:
    data = DotDot()
    data["x"] = 1
    data.y = 2
    assert (data.x, data["y"]) == (1, 2)


def test_kwargs_init() -> None:
    assert DotDot(a=1).a == 1


def test_items_iteration() -> None:
    data = DotDot({"a": 1, "b": 2})
    assert dict(data.items()) == {"a": 1, "b": 2}
    assert [k for k, _ in data.items()] == ["a", "b"]
    assert list(data) == ["a", "b"]
    assert len(data) == 2


def test_nested_dict() -> None:
    data = DotDot({"name1": {"name2": "deep"}})
    assert isinstance(data.name1, DotDot)
    assert data.name1.name2 == "deep"
    assert data["name1"]["name2"] == "deep"


def test_nested_on_set() -> None:
    data = DotDot()
    data.a = {"b": {"c": 1}}
    data["d"] = {"e": 2}
    assert data.a.b.c == 1
    assert data.d.e == 2


def test_dicts_in_lists_are_wrapped() -> None:
    data = DotDot({"items_": [{"a": 1}, 2]})
    assert data.items_[0].a == 1
    assert data.items_[1] == 2


def test_delete() -> None:
    data = DotDot({"a": 1, "b": 2})
    del data.a
    del data["b"]
    assert len(data) == 0


def test_missing_key_errors() -> None:
    data = DotDot()
    with pytest.raises(KeyError):
        _ = data["missing"]
    with pytest.raises(AttributeError):
        _ = data.missing
    with pytest.raises(AttributeError):
        del data.missing
    with pytest.raises(KeyError):
        del data["missing"]


def test_method_names_not_shadowed() -> None:
    data = DotDot({"items": 1})
    assert data["items"] == 1
    assert callable(data.items)


def test_equality_with_dict_and_contains() -> None:
    data = DotDot({"a": {"b": 1}})
    assert data == {"a": {"b": 1}}
    assert "a" in data


def test_does_not_mutate_input() -> None:
    source = {"a": {"b": 1}}
    data = DotDot(source)
    data.a.b = 2
    assert source == {"a": {"b": 1}}


def test_to_dict_roundtrip() -> None:
    source = {"a": {"b": [{"c": 1}]}}
    result = DotDot(source).to_dict()
    assert result == source
    assert type(result["a"]) is dict
    assert type(result["a"]["b"][0]) is dict


def test_repr() -> None:
    assert repr(DotDot({"a": 1})) == "DotDot({'a': 1})"
