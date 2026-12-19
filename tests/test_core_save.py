"""AdaptMem.save refuses a model whose corpus embeddings are missing.

np.save(None) writes an object array, and load() reads embeddings with np.load's
default allow_pickle=False, so such a save could never be loaded back.
"""
from __future__ import annotations

import pytest

from adaptmem.core import AdaptMem


class _Model:
    def __init__(self) -> None:
        self.saved: list[str] = []

    def save(self, path: str) -> None:
        self.saved.append(path)


def test_save_without_embeddings_raises_and_writes_nothing(tmp_path):
    am = AdaptMem()
    model = _Model()
    am._model = model  # type: ignore[assignment]
    out = tmp_path / "am"
    with pytest.raises(RuntimeError, match="No corpus embeddings"):
        am.save(out)
    assert model.saved == []
    assert not out.exists()
