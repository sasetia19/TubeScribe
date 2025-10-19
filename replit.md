# YouTube Transcript API Service

## Overview
A Flask-based REST API service that retrieves transcripts from YouTube videos using the youtube-transcript-api library. The service provides formatted transcript data including timestamps and text segments.

## Recent Changes
- **2025-10-19**: Fixed API implementation
  - Corrected youtube-transcript-api usage to use `list_transcripts()` and `fetch()` methods
  - Added proper error handling for TranscriptsDisabled and NoTranscriptFound exceptions
  - Improved proxy configuration with fallback handling
  - Added languageCode to response format
- **2025-10-19**: Initial project setup
  - Created Flask application with two endpoints
  - Integrated youtube-transcript-api library
  - Added optional Webshare proxy support via environment variables
  - Configured server to run on port 5000

## Project Architecture

### Endpoints
- `GET /` - Health check endpoint
- `GET /transcript?videoId={VIDEO_ID}` - Fetches transcript for a given YouTube video ID

### Response Format
```json
{
  "videoId": "string",
  "language": "string",
  "isGenerated": boolean,
  "captions": [
    {
      "start": number,
      "end": number,
      "text": "string"
    }
  ]
}
```

### Dependencies
- Flask: Web framework
- youtube-transcript-api: YouTube transcript fetching

### Optional Configuration
Set these environment variables to use Webshare proxy:
- `PROXY_USERNAME`: Webshare proxy username
- `PROXY_PASSWORD`: Webshare proxy password

## Running the Application
The Flask server runs on `0.0.0.0:5000` and is accessible via the Replit webview.

## Example Usage
```
GET /transcript?videoId=dQw4w9WgXcQ
```
