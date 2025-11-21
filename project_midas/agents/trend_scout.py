import logging
from dataclasses import dataclass, field
from typing import List, Optional
from pytrends.request import TrendReq
import pandas as pd
from requests.exceptions import RequestException

# Configure logging
logger = logging.getLogger(__name__)

@dataclass
class ContentBrief:
    """
    Data structure representing a content brief for a trending topic.
    """
    topic: str
    metadata: Optional[dict] = field(default_factory=dict)

class TrendScout:
    """
    Agent responsible for fetching trending topics from Google Trends.
    """

    def __init__(self, hl: str = 'en-US', tz: int = 360, retries: int = 2, backoff_factor: float = 0.1):
        """
        Initialize the TrendScout agent.

        Args:
            hl (str): Host language for accessing Google Trends.
            tz (int): Timezone offset in minutes.
            retries (int): Number of retries for requests.
            backoff_factor (float): Backoff factor for retries.
        """
        self.pytrends = TrendReq(hl=hl, tz=tz, retries=retries, backoff_factor=backoff_factor)

    def fetch_trends(self, geo: str = 'united_states') -> List[ContentBrief]:
        """
        Fetch daily trending searches from Google Trends.

        Args:
            geo (str): Geolocation for trends (e.g., 'united_states').
                       Note: specific country names are required by pytrends for this method.

        Returns:
            List[ContentBrief]: A list of content briefs based on trending topics.

        Raises:
            RequestException: If a network error occurs.
            Exception: For other unforeseen errors.
        """
        try:
            logger.info(f"Fetching trending searches for geo: {geo}")
            # trending_searches returns a DataFrame with one column containing trends
            trends_df = self.pytrends.trending_searches(pn=geo)

            if trends_df.empty:
                logger.warning(f"No trending searches found for {geo}")
                return []

            content_briefs = []
            # The dataframe usually has one column with the trends.
            # We iterate over the first column.
            for trend in trends_df.iloc[:, 0]:
                 content_briefs.append(ContentBrief(topic=str(trend)))

            logger.info(f"Successfully fetched {len(content_briefs)} trends.")
            return content_briefs

        except RequestException as e:
            logger.error(f"Network error while fetching trends: {e}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred in fetch_trends: {e}")
            raise

    def fetch_realtime_trends(self, geo: str = 'US') -> List[ContentBrief]:
        """
        Fetch realtime trending searches from Google Trends.

        Args:
            geo (str): Geolocation for trends (alpha-2 code, e.g., 'US').

        Returns:
            List[ContentBrief]: A list of content briefs based on trending topics.

        Raises:
            RequestException: If a network error occurs.
            Exception: For other unforeseen errors.
        """
        try:
            logger.info(f"Fetching realtime trending searches for geo: {geo}")
            # realtime_trending_searches returns a DataFrame
            trends_df = self.pytrends.realtime_trending_searches(pn=geo)

            if trends_df.empty:
                logger.warning(f"No realtime trending searches found for {geo}")
                return []

            content_briefs = []
            # realtime trends df has columns like 'title', 'entityNames', etc.
            if 'title' in trends_df.columns:
                for title in trends_df['title']:
                    content_briefs.append(ContentBrief(topic=str(title)))
            else:
                 # Fallback if structure is different
                 for trend in trends_df.iloc[:, 0]:
                     content_briefs.append(ContentBrief(topic=str(trend)))

            logger.info(f"Successfully fetched {len(content_briefs)} realtime trends.")
            return content_briefs

        except RequestException as e:
            logger.error(f"Network error while fetching realtime trends: {e}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred in fetch_realtime_trends: {e}")
            raise
