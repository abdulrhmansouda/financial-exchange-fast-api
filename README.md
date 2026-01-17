# Financial Exchange API

A FastAPI application for retrieving financial market data, including current gold prices. Containerized with Docker for easy deployment.

## Project Structure

```
.
├── main.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## Features

- Get current gold price per troy ounce
- Get current gold price per gram
- 24-hour price change tracking
- Health check endpoint
- Auto-generated API documentation

## Quick Start

### Option 1: Using Docker Compose (Recommended)

```bash
# Build and run
docker-compose up --build

# Run in detached mode
docker-compose up -d

# Stop the container
docker-compose down
```

### Option 2: Using Docker directly

```bash
# Build the image
docker build -t financial-exchange-api .

# Run the container
docker run -d -p 8000:8000 --name financial-api financial-exchange-api

# Stop the container
docker stop financial-api
docker rm financial-api
```

## API Endpoints

Once running, access the API at `http://localhost:8000`

### Main Endpoints

- **GET /** - API information and available endpoints
- **GET /api/gold/price** - Current gold price per troy ounce
- **GET /api/gold/price/gram** - Current gold price per gram
- **GET /health** - Health check endpoint
- **GET /docs** - Interactive API documentation (Swagger UI)
- **GET /redoc** - Alternative API documentation

## Testing the API

```bash
# API information
curl http://localhost:8000/

# Get gold price (troy ounce)
curl http://localhost:8000/api/gold/price

# Get gold price (gram)
curl http://localhost:8000/api/gold/price/gram

# Health check
curl http://localhost:8000/health
```

## Example Response

### GET /api/gold/price

```json
{
  "price_usd": 2055.50,
  "currency": "USD",
  "unit": "troy ounce",
  "timestamp": "2026-01-17T10:30:00.000000",
  "change_24h": 15.25,
  "change_percent_24h": 0.75
}
```

### GET /api/gold/price/gram

```json
{
  "price_usd": 66.09,
  "currency": "USD",
  "unit": "gram",
  "timestamp": "2026-01-17T10:30:00.000000",
  "change_24h": 0.49,
  "change_percent_24h": 0.75
}
```

## Development

To run locally without Docker:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## Notes

- The application runs on port 8000
- Currently uses simulated gold price data for demonstration
- In production, integrate with a real financial data API (e.g., Alpha Vantage, Metals-API)
- FastAPI automatically generates interactive documentation at `/docs`
- All timestamps are in UTC

## Future Enhancements

- Add more precious metals (silver, platinum, palladium)
- Add currency conversion
- Add historical price data endpoints
- Integrate with real-time market data providers
- Add authentication and rate limiting