from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Product:
    product_id: str
    product_name: str
    category: str
    price_myr: Optional[float] = None
    rating: Optional[float] = None
    review_count: int = 0
    commission_myr: float = 0.0
    product_url: str = ""
    problem_solved: str = ""
    target_audience: str = ""
    video_potential: float = 0.0
    competition: float = 3.0
    score: Optional[float] = None
    status: str = "candidate"
    risk_flags: list[str] = field(default_factory=list)
