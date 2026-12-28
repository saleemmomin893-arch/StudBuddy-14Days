
from youtube_transcript_api import YouTubeTranscriptApi

video_id = "https://www.codewithharry.com/courses"

print("Testing video ID:", video_id)

api = YouTubeTranscriptApi()

try:
    transcript = api.fetch(video_id)

    print("\nTRANSCRIPT SUCCESSFULLY FETCHED\n")

    for item in transcript:
        print(item.text)

except Exception as e:
    print("\nTRANSCRIPT ERROR:", e)
