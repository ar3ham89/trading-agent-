# Trading AI Agent 🤖📈

An AI-powered trading assistant that combines OpenRouter's language models with Binance market data to provide intelligent trading analysis and recommendations.

## Features

- **AI-Powered Analysis**: Leverages OpenRouter for advanced market analysis
- **Real-Time Data**: Integrates with Binance API for live market data
- **RESTful API**: Easy-to-use endpoints for trading analysis and chat
- **Async Support**: Built on FastAPI for high performance
- **Error Handling**: Retry logic with exponential backoff
- **Type Safety**: Pydantic models for request/response validation

## Installation

1. Clone the repository:
```bash
git clone https://github.com/ar3ham89/trading-agent-.git
cd trading-agent-
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

## Configuration

Get your API keys:
- **OpenRouter**: https://openrouter.ai/keys
- **Binance**: https://www.binance.com/en/account/api-management

Edit `.env` and add your credentials.

## Running the Server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

Access the interactive docs: `http://localhost:8000/docs`

## API Endpoints

### Health Check
```
GET /health
```

### Analyze a Trading Pair
```
POST /analyze
{
  "symbol": "BTCUSDT",
  "timeframe": "1h",
  "prompt": "Should I buy BTC now?"
}
```

### Chat with AI
```
POST /chat
{
  "messages": [
    {"role": "user", "content": "What's your take on ETH?"}
  ]
}
```

### Get Markets
```
GET /markets
```

## Usage Examples

### Using cURL
```bash
# Analyze BTC
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"symbol":"BTCUSDT","timeframe":"1h"}'

# Chat with AI
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"What is Bitcoin?"}]}'
```

### Using Python
```python
import httpx
import asyncio

async def main():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/analyze",
            json={"symbol": "BTCUSDT", "timeframe": "1h"}
        )
        print(response.json())

asyncio.run(main())
```

## Project Structure

```
trading-agent-/
├── main.py              # FastAPI application
├── binance.py           # Binance provider
├── openrouter.py        # OpenRouter client
├── config.py            # Configuration
├── requirements.txt     # Dependencies
├── .env.example         # Environment template
└── README.md           # This file
```

## Future Enhancements

- [ ] Portfolio management
- [ ] Trading signals and alerts
- [ ] Historical backtest analysis
- [ ] Multi-exchange support
- [ ] WebSocket streaming
- [ ] Database for trade history
- [ ] Risk management tools
- [ ] Sentiment analysis

## License

MIT License

## Support

For issues and questions, please open an issue on GitHub.