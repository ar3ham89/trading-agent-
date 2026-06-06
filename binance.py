import httpx
from tenacity import retry, stop_after_attempt, wait_exponential
import logging

logger = logging.getLogger(__name__)

class BinanceProvider:
    BASE_URL = "https://api.binance.com/api/v3"
    
    def __init__(self, api_key: str = None, api_secret: str = None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.client = httpx.AsyncClient()
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential())
    async def get_market_data(self, symbol: str, timeframe: str = "1h", limit: int = 100):
        """Fetch OHLCV data from Binance"""
        try:
            url = f"{self.BASE_URL}/klines"
            params = {
                "symbol": symbol.upper(),
                "interval": timeframe,
                "limit": limit
            }
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            
            klines = response.json()
            # Format data
            return {
                "symbol": symbol,
                "timeframe": timeframe,
                "latest_price": float(klines[-1][4]),
                "high_24h": max(float(k[2]) for k in klines),
                "low_24h": min(float(k[3]) for k in klines),
                "volume": float(klines[-1][7]),
                "candles": len(klines)
            }
        except Exception as e:
            logger.error(f"Error fetching market data: {str(e)}")
            raise
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential())
    async def get_markets(self, limit: int = 20):
        """Get top trading pairs by volume"""
        try:
            url = f"{self.BASE_URL}/ticker/24hr"
            response = await self.client.get(url)
            response.raise_for_status()
            
            tickers = response.json()
            # Sort by volume and return top pairs
            sorted_tickers = sorted(
                tickers,
                key=lambda x: float(x.get("quoteAssetVolume", 0)),
                reverse=True
            )[:limit]
            
            return [
                {
                    "symbol": t["symbol"],
                    "price": float(t["lastPrice"]),
                    "volume": float(t["quoteAssetVolume"])
                }
                for t in sorted_tickers
            ]
        except Exception as e:
            logger.error(f"Error fetching markets: {str(e)}")
            raise
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()