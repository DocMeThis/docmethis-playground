"""Shopping cart state for the demo shop."""

from __future__ import annotations

from dataclasses import dataclass, field

from demo_shop.catalog import Product


@dataclass
class Cart:
    """A shopping cart holding products for checkout.

    Attributes
    ----------
    items : list[Product]
        Products in the cart, in insertion order.
    _customer_id : str | None
        Identifier of the customer owning the cart.

    """

    items: list[Product] = field(default_factory=list)
    _customer_id: str | None = None

    @property
    def total_cents(self) -> int:
        """Return the total price of the cart in cents.

        Returns
        -------
        int
            Sum of the unit prices of the products in the cart.

        """
        return sum(product.price_cents for product in self.items)

    @property
    def customer_id(self) -> str | None:
        """Return the identifier of the customer owning the cart.

        Returns
        -------
        str | None
            Customer identifier, or ``None`` when the cart is anonymous.

        """
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value: str | None) -> None:
        """Assign the identifier of the customer owning the cart.

        Parameters
        ----------
        value : str | None
            Customer identifier, or ``None`` to make the cart anonymous.

        """
        self._customer_id = value