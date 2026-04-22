from youtube_transcript_api import YouTubeTranscriptApi

class Youtube:
    def __init__(self, video_link: str):
        self.video_id = self.get_video_id(video_link)

    def get_video_id(self, url):
        if "v=" in url:
            return url.split("v=")[1].split("&")[0]
        elif "youtu.be" in url:
            return url.split("/")[-1]
        return None

    def getTranscript(self):
        print("Please wait! Fetching transcript...")
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(self.video_id)
        full_text = " ".join([snippet.text for snippet in fetched])
        return full_text