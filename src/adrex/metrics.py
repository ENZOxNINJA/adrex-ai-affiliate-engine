def ctr(clicks: int, views: int) -> float:
    return clicks / views if views else 0.0


def cvr(orders: int, clicks: int) -> float:
    return orders / clicks if clicks else 0.0


def epc(commission_myr: float, clicks: int) -> float:
    return commission_myr / clicks if clicks else 0.0


def rpm(commission_myr: float, views: int) -> float:
    return commission_myr / views * 1000 if views else 0.0
