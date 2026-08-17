from .models import Product


def _clamp(value: float, low: float = 0.0, high: float = 5.0) -> float:
    return max(low, min(high, value))


def score_product(product: Product) -> float:
    """Return an explainable 0-100 commercial opportunity score."""
    reviews = product.review_count
    demand = 5.0 if reviews >= 1000 else 4.0 if reviews >= 300 else 3.0 if reviews >= 50 else 2.0
    economics = (
        5.0 if product.commission_myr >= 10 else
        4.0 if product.commission_myr >= 5 else
        3.0 if product.commission_myr >= 2 else 2.0
    )
    trust = (
        5.0 if (product.rating or 0) >= 4.7 else
        4.0 if (product.rating or 0) >= 4.4 else
        3.0 if (product.rating or 0) >= 4.0 else 2.0
    )
    competition_score = 5.0 - _clamp(product.competition)
    problem_score = 3.0
    price_score = 3.0
    repeat_score = 3.0

    total = (
        demand / 5 * 25
        + economics / 5 * 20
        + problem_score / 5 * 15
        + _clamp(product.video_potential) / 5 * 15
        + trust / 5 * 10
        + price_score / 5 * 5
        + competition_score / 5 * 5
        + repeat_score / 5 * 5
    )
    return round(total, 2)


def classify_score(score: float) -> str:
    if score >= 80:
        return "produce"
    if score >= 70:
        return "test"
    if score >= 60:
        return "watch"
    return "ignore"


def evaluate_product(product: Product) -> Product:
    product.score = score_product(product)
    product.status = classify_score(product.score)
    return product
