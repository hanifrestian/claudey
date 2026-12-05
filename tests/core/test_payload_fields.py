from types import SimpleNamespace

from claudey.core.payload_fields import is_sequence, payload_field, string_or_none


def test_payload_field_reads_mapping_keys_and_object_attributes() -> None:
    assert payload_field({"id": "a"}, "id") == "a"
    assert payload_field(SimpleNamespace(id="b"), "id") == "b"
    assert payload_field({"id": "a"}, "missing") is None
    assert payload_field(SimpleNamespace(), "missing") is None


def test_is_sequence_excludes_text_and_bytes() -> None:
    assert is_sequence([1, 2])
    assert is_sequence((1,))
    assert not is_sequence("abc")
    assert not is_sequence(b"abc")
    assert not is_sequence(bytearray(b"abc"))
    assert not is_sequence({"a": 1})


def test_string_or_none_keeps_only_strings() -> None:
    assert string_or_none("x") == "x"
    assert string_or_none("") == ""
    assert string_or_none(1) is None
    assert string_or_none(None) is None
