import aiohttp
import logging
from datetime import datetime, timedelta
from typing import List, Tuple

logger = logging.getLogger(__name__)


class NewsAPIService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2"

    async def get_news(self, query: str) -> List[Tuple]:
        from_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        url = f"{self.base_url}/everything"
        params = {
            "q": query,
            "language": "ru",
            "sortBy": "publishedAt",
            "pageSize": 3,
            "from": from_date,
            "apiKey": self.api_key
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as resp:
                    logger.info(f"🌐 NewsAPI status: {resp.status}")
                    data = await resp.json()
                    logger.info(f"📊 Total results: {data.get('totalResults', 0)}")

                    if data.get('status') != 'ok' or not data['articles']:
                        logger.warning(f"No news for '{query}'")
                        return []

                    articles = []
                    for article in data['articles'][:3]:
                        if not article.get('title') or not article.get('url'):
                            continue
                        articles.append((
                            article['title'],
                            article['description'] or "Описание отсутствует",
                            article['url'],
                            article['source']['name']
                        ))
                        logger.info(f"✅ Article: {article['title'][:50]}... | Source: {article['source']['name']}")

                    return articles
        except Exception as e:
            logger.error(f"❌ NewsAPI error: {e}")
            return []

    async def get_category_news(self, category: str) -> List[Tuple]:
        category_queries = {
            "technology": "technology OR programming",
            "general": "world OR international OR global",
            "sports": "football OR sport",
            "russia": "Russia"
        }
        query = category_queries.get(category, category)
        return await self.get_news(query)

