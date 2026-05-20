import pytest
from app.evaluation.scorer import normalize_score

def test_normalize_score_normal():
    assert normalize_score(8, 10) == 80.0

def test_normalize_score_perfect():
    assert normalize_score(10, 10) == 100.0

def test_normalize_score_zero():
    assert normalize_score(0, 10) == 0.0

def test_normalize_score_exceeds_max():
    with pytest.raises(ValueError):
        normalize_score(15, 10)

def test_normalize_score_negative_raw():
    with pytest.raises(ValueError):
        normalize_score(-5, 10)

def test_normalize_score_invalid_max_score():
    with pytest.raises(ValueError):
        normalize_score(5, 0)
    with pytest.raises(ValueError):
        normalize_score(5, -10)