import pytest

from beelianalyse.pipeline.update_docs import update_docs


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_only_existing_doc_files_are_updated(tmp_path):
    results, docs = tmp_path / "results", tmp_path / "docs"
    _write(results / "h1/ana.csv", "yeni")
    _write(results / "h1/avrupa.csv", "yeni")
    _write(docs / "h1/ana.csv", "eski")
    assert update_docs(results, docs) == 1
    assert (docs / "h1/ana.csv").read_text() == "yeni"
    assert not (docs / "h1/avrupa.csv").exists()


def test_missing_result_changes_nothing(tmp_path):
    results, docs = tmp_path / "results", tmp_path / "docs"
    _write(results / "a.csv", "yeni")
    _write(docs / "a.csv", "eski")
    _write(docs / "b.csv", "eski")
    with pytest.raises(FileNotFoundError, match="b.csv"):
        update_docs(results, docs)
    assert (docs / "a.csv").read_text() == "eski"
