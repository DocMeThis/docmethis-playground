"""Small, deliberately transparent pricing rules."""

from __future__ import annotations


def calculate_total(
    price_cents: int, quantity: int, discount_code: str | None = None
) -> int:
    """Calculate an order total in cents.

    Parameters
    ----------
    price_cents : int
        Unit price in cents.
    quantity : int
        Number of units to charge.
    discount_code : str | None, optional
        Optional code for a ten percent discount.

    Returns
    -------
    int
        Total price in cents after the discount.

    Raises
    ------
    ValueError
        If the price or quantity is negative, or if the quantity is zero.
    TypeError
        Raised when not isinstance(discount_code, str). Observed message: "discount_code
        must be an str".
    """
    if price_cents < 0:
        raise ValueError("price cannot be negative")
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    if not isinstance(discount_code, str):
        raise TypeError("discount_code must be an str")

    subtotal = price_cents * quantity
    discount = _read_discount(discount_code or "")
    return __apply_discount(subtotal, discount)


def _read_discount(code: str) -> int:
    """Return the discount percentage for a known code.

    Parameters
    ----------
    code : str
        Discount code to inspect.

    Returns
    -------
    int
        Discount percentage, or zero when the code is unknown.

    """
    return 10 if code == "WELCOME10" else 0


def __apply_discount(amount_cents: int, discount_percent: int) -> int:
    """Return the amount after a percentage discount, rounded down.

    Parameters
    ----------
    amount_cents : int
        Amount to discount, in cents.
    discount_percent : int
        Discount to apply, as a percentage.

    Returns
    -------
    int
        Discounted amount in cents.

    """
    return amount_cents - (amount_cents * discount_percent // 100)
