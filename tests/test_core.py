from adrex.metrics import ctr, cvr, epc, rpm
from adrex.models import Product
from adrex.scoring import classify_score, evaluate_product


def test_product_scoring_and_classification():
    product = Product(
        product_id="T001",
        product_name="Test Product",
        category="technology",
        rating=4.8,
        review_count=1500,
        commission_myr=10,
        video_potential=5,
        competition=2,
    )
    result = evaluate_product(product)
    assert result.score >= 80
    assert result.status == "produce"


def test_score_bands():
    assert classify_score(80) == "produce"
    assert classify_score(70) == "test"
    assert classify_score(60) == "watch"
    assert classify_score(59.99) == "ignore"


def test_metrics():
    assert ctr(100, 10_000) == 0.01
    assert cvr(10, 100) == 0.10
    assert epc(20, 100) == 0.20
    assert rpm(20, 10_000) == 2.0


def test_zero_division_is_safe():
    assert ctr(1, 0) == 0
    assert cvr(1, 0) == 0
    assert epc(10, 0) == 0
    assert rpm(10, 0) == 0
