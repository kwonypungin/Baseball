from typing import Dict, Optional, List

class AffiliateManager:
    """
    Manages affiliate products and their links.
    """

    def __init__(self):
        # In a real scenario, this might load from a database or config file
        self.products: Dict[str, str] = {
            'Jasper AI': 'https://jasper.ai?fpr=midas',
            'SEMrush': 'https://semrush.com/partner/midas',
            'Grammarly': 'https://grammarly.com/go/midas',
            'Bluehost': 'https://bluehost.com/track/midas'
        }

    def get_products(self) -> Dict[str, str]:
        """Returns the dictionary of affiliate products."""
        return self.products

    def get_link(self, product_name: str) -> Optional[str]:
        """Returns the affiliate link for a given product name."""
        return self.products.get(product_name)

    def add_product(self, name: str, link: str) -> None:
        """Adds a new affiliate product."""
        self.products[name] = link
