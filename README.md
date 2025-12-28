# Instagram Follower Count Microservice

A simple Python microservice that fetches Instagram user follower counts only using [instaloader](https://github.com/instaloader/instaloader). Designed to be deployed on Railway, Render, or Fly.io and called from edge functions.

## Features

- ✅ Fetch follower count for any Instagram username
- ✅ CORS enabled for edge function calls
- ✅ Health check endpoints
- ✅ Error handling for private profiles, non-existent users, etc.

## API Endpoints

### Health Check
```
GET /
GET /health
```

### Get Follower Count
```
GET /followers/{username}
```

**Example:**
```bash
curl https://your-service.railway.app/followers/natgeo
```

**Response:**
```json
{
  "username": "natgeo",
  "follower_count": 250000000
}
```

## Local Development

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the service:**
```bash
python app.py
```

Or with uvicorn directly:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

3. **Test the endpoint:**
```bash
curl http://localhost:8000/followers/natgeo
```

## Environment Variables

- `PORT` - Port to run the server on (default: 8000)

**Note:** This service works without login for public Instagram profiles only. Private profiles will return a 403 error.

## Deployment

### Railway

1. **Install Railway CLI:**
```bash
npm i -g @railway/cli
railway login
```

2. **Initialize and deploy:**
```bash
railway init
railway up
```

3. **Get your service URL:**
```bash
railway domain
```

### Render

1. **Create a new Web Service** on [Render Dashboard](https://dashboard.render.com)

2. **Connect your repository** or use the Render CLI

3. **Configure:**
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - **Environment:** Python 3

4. **Deploy!**

### Fly.io

1. **Install Fly CLI:**
```bash
curl -L https://fly.io/install.sh | sh
fly auth login
```

2. **Initialize:**
```bash
fly launch
```

3. **Deploy:**
```bash
fly deploy
```

## Usage from Edge Function

Example edge function call (JavaScript/TypeScript):

```javascript
async function getFollowerCount(username) {
  const response = await fetch('https://your-service.railway.app/followers/' + username);
  
  if (!response.ok) {
    throw new Error(`Failed to fetch: ${response.statusText}`);
  }
  
  const data = await response.json();
  return data.follower_count;
}
```

## Error Handling

The API returns appropriate HTTP status codes:

- `200` - Success
- `400` - Bad request (empty username)
- `403` - Private profile (login required)
- `404` - Profile not found
- `500` - Server error
- `503` - Connection error

## Rate Limits

Instagram has rate limits. For production use:
- Consider implementing caching
- Add request throttling/queuing if needed
- Monitor for rate limit errors

## License

MIT

