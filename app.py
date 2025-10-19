from flask import Flask, request, jsonify
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import os

app = Flask(__name__)

PROXY_USERNAME = os.getenv("PROXY_USERNAME")
PROXY_PASSWORD = os.getenv("PROXY_PASSWORD")

if PROXY_USERNAME and PROXY_PASSWORD:
    try:
        from youtube_transcript_api.proxies import WebshareProxyConfig
        proxy_config = WebshareProxyConfig(
            proxy_username=PROXY_USERNAME,
            proxy_password=PROXY_PASSWORD,
        )
        proxy_enabled = True
    except ImportError:
        proxy_enabled = False
        proxy_config = None
else:
    proxy_enabled = False
    proxy_config = None

@app.route('/')
def home():
    return "✅ YouTube Transcript API is running!"

@app.route('/transcript')
def get_transcript():
    video_id = request.args.get("videoId")
    if not video_id:
        return jsonify({"error": "Missing videoId parameter"}), 400

    try:
        if proxy_enabled and proxy_config:
            ytt_api = YouTubeTranscriptApi(proxy_config=proxy_config)
            transcript_list = ytt_api.list(video_id)
        else:
            ytt_api = YouTubeTranscriptApi()
            transcript_list = ytt_api.list(video_id)
        
        transcript = transcript_list.find_transcript(['en'])
        
        transcript_data = transcript.fetch()
        
        result = [
            {
                "start": item["start"],
                "end": item["start"] + item["duration"],
                "text": item["text"]
            }
            for item in transcript_data
        ]
        
        return jsonify({
            "videoId": video_id,
            "language": transcript.language,
            "languageCode": transcript.language_code,
            "isGenerated": transcript.is_generated,
            "captions": result
        })

    except TranscriptsDisabled:
        return jsonify({"error": "Transcripts are disabled for this video"}), 404
    except NoTranscriptFound:
        return jsonify({"error": "No transcript found for this video in the requested language"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
