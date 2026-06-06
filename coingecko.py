import httpx
from tenacity import retry, stop_after_attempt, wait_exponential
import logging

logger = logging.getLogger(__name__)

class CoinGeckoProvider:
    BASE_URL = "https://api.coingecko.com/api/v3"
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
        self.client = httpx.AsyncClient()
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential())
    async def get_market_data(self, coin_id: str, vs_currency: str = "usd"):
        """Fetch market data from CoinGecko"""
        try:
            url = f"{self.BASE_URL}/coins/{coin_id}"
            params = {
                "localization": False,
                "tickers": False,
                "market_data": True,
                "community_data": False,
                "developer_data": False
            }
            if self.api_key:
                params["x_cg_pro_api_key"] = self.api_key
            
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            market_data = data.get("market_data", {})
            
            # Format data
            return {
                "coin_id": coin_id,
                "symbol": data.get("symbol", "").upper(),
                "name": data.get("name", ""),
                "current_price": market_data.get("current_price", {}).get(vs_currency),
                "market_cap": market_data.get("market_cap", {}).get(vs_currency),
                "high_24h": market_data.get("high_24h", {}).get(vs_currency),
                "low_24h": market_data.get("low_24h", {}).get(vs_currency),
                "price_change_24h": market_data.get("price_change_24h"),
                "price_change_percentage_24h": market_data.get("price_change_percentage_24h"),
                "market_cap_rank": data.get("market_cap_rank"),
                "total_volume": market_data.get("total_volume", {}).get(vs_currency),
                "circulating_supply": market_data.get("circulating_supply"),
                "max_supply": market_data.get("max_supply"),
                "ath": market_data.get("ath", {}).get(vs_currency),
                "atl": market_data.get("atl", {}).get(vs_currency)
            }\n        except Exception as e:
            logger.error(f"Error fetching market data: {str(e)}")\n            raise\n    \n    @retry(stop=stop_after_attempt(3), wait=wait_exponential())
    async def get_markets(self, vs_currency: str = "usd", order: str = "market_cap_desc", limit: int = 20):
        """Get top cryptocurrencies by market cap"""
        try:
            url = f"{self.BASE_URL}/markets"
            params = {
                "vs_currency": vs_currency,
                "order": order,
                "per_page": limit,
                "page": 1,
                "sparkline": False
            }
            if self.api_key:
                params["x_cg_pro_api_key"] = self.api_key
            
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            
            markets = response.json()
            
            return [
                {
                    "id": m.get("id"),
                    "symbol": m.get("symbol", "").upper(),
                    "name": m.get("name"),
                    "price": m.get("current_price"),
                    "market_cap": m.get("market_cap"),
                    "market_cap_rank": m.get("market_cap_rank"),
                    "price_change_24h": m.get("price_change_24h"),
                    "price_change_percentage_24h": m.get("price_change_percentage_24h")
                }
                for m in markets
            ]
        except Exception as e:
            logger.error(f"Error fetching markets: {str(e)}")
            raise
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential())
    async def get_historical_data(self, coin_id: str, days: int = 30, vs_currency: str = "usd"):
        """Fetch historical price data from CoinGecko"""
        try:
            url = f"{self.BASE_URL}/coins/{coin_id}/market_chart"
            params = {
                "vs_currency": vs_currency,
                "days": days,
                "interval": "daily"
            }
            if self.api_key:
                params["x_cg_pro_api_key"] = self.api_key
            
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            prices = data.get("prices", [])
            
            return {
                "coin_id": coin_id,
                "days": days,
                "prices": [{"timestamp": p[0], "price": p[1]} for p in prices]
            }
        except Exception as e:
            logger.error(f"Error fetching historical data: {str(e)}")
            raise
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
