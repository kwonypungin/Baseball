import logging
import re
from typing import List, Tuple, Set
from project_midas.agents.affiliate_manager import AffiliateManager

# Configure logger
logger = logging.getLogger(__name__)

class Writer:
    """
    Agent responsible for writing blog posts and inserting affiliate links.
    """

    def __init__(self, affiliate_manager: AffiliateManager = None):
        self.affiliate_manager = affiliate_manager or AffiliateManager()
        self.inserted_links_history: List[str] = []

    def generate_post(self, raw_content: str) -> Tuple[str, List[str]]:
        """
        Processes raw content and inserts affiliate links where product names appear.

        Args:
            raw_content (str): The draft blog post content.

        Returns:
            Tuple[str, List[str]]: The modified content with links, and a list of inserted links.
        """
        products = self.affiliate_manager.get_products()
        modified_content = raw_content
        inserted_links: Set[str] = set()

        for product_name, link in products.items():
            # Escape product name for regex usage
            escaped_name = re.escape(product_name)

            # Pattern: word boundary, product name, word boundary.
            # We also want to make sure we don't replace something that's already part of a markdown link.
            # But detecting "inside a markdown link" with just regex is hard.
            # For now, the simple boundary check + limiting count=1 is a good improvement.
            # To prevent double linking, we can check if the link is already present in the context.
            # However, a simpler robust approach for this task is to just apply the replacement once.

            pattern = re.compile(r'\b' + escaped_name + r'\b')

            if pattern.search(modified_content):
                # Check if we've already inserted this specific link manually to avoid duplicates if run multiple times
                # (though the prompt implies a single pass).

                markdown_link = f"[{product_name}]({link})"

                # To avoid replacing an already existing link (e.g. if we run this twice),
                # we can check if the replacement string exists.
                if markdown_link not in modified_content:
                    # re.sub with count=1 to replace only the first occurrence
                    modified_content = pattern.sub(markdown_link, modified_content, count=1)
                    inserted_links.add(link)
                    logger.info(f"Inserted affiliate link for {product_name}")

        inserted_list = list(inserted_links)
        self.inserted_links_history.extend(inserted_list)

        return modified_content, inserted_list

    def get_insertion_history(self) -> List[str]:
        """Returns the history of all inserted links by this writer instance."""
        return self.inserted_links_history
