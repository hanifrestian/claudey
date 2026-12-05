import json
from pathlib import Path

from claudey.config.json_records import read_json_records, write_json_records


def test_read_returns_empty_for_missing_corrupt_or_non_list_files(
    tmp_path: Path,
) -> None:
    missing = tmp_path / "missing.json"
    corrupt = tmp_path / "corrupt.json"
    corrupt.write_text("{not json", encoding="utf-8")
    mapping = tmp_path / "mapping.json"
    mapping.write_text('{"a": 1}', encoding="utf-8")

    assert read_json_records(missing) == []
    assert read_json_records(corrupt) == []
    assert read_json_records(mapping) == []


def test_read_skips_rows_that_are_not_objects(tmp_path: Path) -> None:
    path = tmp_path / "rows.json"
    path.write_text('[{"id": "a"}, 1, "b", {"id": "c"}]', encoding="utf-8")

    assert read_json_records(path) == [{"id": "a"}, {"id": "c"}]


def test_write_creates_parents_and_leaves_no_temp_file(tmp_path: Path) -> None:
    path = tmp_path / "nested" / "rows.json"

    write_json_records(path, [{"id": "a"}])

    assert json.loads(path.read_text(encoding="utf-8")) == [{"id": "a"}]
    assert path.read_text(encoding="utf-8").endswith("\n")
    assert not path.with_suffix(".json.tmp").exists()
    assert read_json_records(path) == [{"id": "a"}]
