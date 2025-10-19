# YouTube Transcript API Service

A Flask-based REST API service that retrieves YouTube video transcripts with optional proxy support.

## Features

- Simple REST API endpoints for fetching YouTube transcripts
- Optional Webshare proxy configuration for bypassing IP bans
- Formatted transcript data with timestamps
- Comprehensive error handling

## API Endpoints

### Health Check
```
GET /
```

Returns a status message indicating the service is running.

**Response:**
```
✅ YouTube Transcript API is running!
```

### Get Transcript
```
GET /transcript?videoId={VIDEO_ID}
```

Retrieves the transcript for a given YouTube video ID.

**Parameters:**
- `videoId` (required): The YouTube video ID (not the full URL)

**Response:**
```json
{
  "videoId": "abc123",
  "language": "English",
  "languageCode": "en",
  "isGenerated": false,
  "captions": [
    {
      "start": 0.0,
      "end": 4.5,
      "text": "Hello world"
    }
  ]
}
```

**Error Responses:**
- `400` - Missing videoId parameter
- `404` - Transcripts disabled or not found for the video
- `500` - Server error (includes detailed error message)

## Configuration

### Optional Proxy Setup

If you're running this on a cloud platform (AWS, GCP, Azure, Replit, etc.), YouTube may block requests from your IP. To work around this, you can configure Webshare proxy credentials via environment variables:

1. Sign up for [Webshare](https://www.webshare.io/) and get residential proxy credentials
2. Set the following environment variables in Replit:
   - `PROXY_USERNAME`: Your Webshare proxy username
   - `PROXY_PASSWORD`: Your Webshare proxy password

The service will automatically use the proxy if these credentials are provided.

## Example Usage

### Using curl
```bash
# Get transcript for a video
curl "http://localhost:5000/transcript?videoId=dQw4w9WgXcQ"
```

### Using JavaScript/Fetch
```javascript
const videoId = 'dQw4w9WgXcQ';
const response = await fetch(`/transcript?videoId=${videoId}`);
const data = await response.json();
console.log(data.captions);
```

### Using Python
```python
import requests

video_id = 'dQw4w9WgXcQ'
response = requests.get(f'http://localhost:5000/transcript?videoId={video_id}')
data = response.json()
print(data['captions'])
```

## Known Limitations

- Currently only fetches English (`en`) transcripts by default
- When running on cloud platforms without proxy configuration, you may encounter IP blocking from YouTube
- Transcripts must be available on YouTube (not all videos have transcripts)

## Dependencies

- Flask - Web framework
- youtube-transcript-api - YouTube transcript fetching library

## Running Locally

The service is configured to run on port 5000:

```bash
python app.py
```

## Notes

- This is a development server. For production use, consider using a production WSGI server like Gunicorn
- The service returns English transcripts by default. Future versions may support multiple languages
