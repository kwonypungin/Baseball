from unittest.mock import MagicMock, patch
import pandas as pd
from project_midas.agents.trend_scout import TrendScout, ContentBrief

def test_trend_scout_mock():
    print("Testing TrendScout with mock data...")

    # Mock data for trending searches
    mock_df = pd.DataFrame(['Topic A', 'Topic B'], columns=['0'])

    with patch('project_midas.agents.trend_scout.TrendReq') as MockTrendReq:
        mock_instance = MockTrendReq.return_value
        mock_instance.trending_searches.return_value = mock_df

        scout = TrendScout()
        briefs = scout.fetch_trends(geo='united_states')

        assert len(briefs) == 2
        assert briefs[0].topic == 'Topic A'
        assert briefs[1].topic == 'Topic B'
        print("fetch_trends test passed!")

    # Mock data for realtime trends
    mock_realtime_df = pd.DataFrame({'title': ['Realtime Topic 1', 'Realtime Topic 2']})

    with patch('project_midas.agents.trend_scout.TrendReq') as MockTrendReq:
        mock_instance = MockTrendReq.return_value
        mock_instance.realtime_trending_searches.return_value = mock_realtime_df

        scout = TrendScout()
        briefs = scout.fetch_realtime_trends(geo='US')

        assert len(briefs) == 2
        assert briefs[0].topic == 'Realtime Topic 1'
        print("fetch_realtime_trends test passed!")

if __name__ == "__main__":
    test_trend_scout_mock()
