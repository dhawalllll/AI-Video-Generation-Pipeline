import requests

PEXELS_KEY = "6ZwHTV0XE5wxlhzKYnr1AeWbgDvuWxWIAWKLYeZowyzjKmgQMeRyh4gX"

def fetch_video(topic):
    url = f"https://api.pexels.com/videos/search?query={topic}&per_page=1"
    headers = {"Authorization": "6ZwHTV0XE5wxlhzKYnr1AeWbgDvuWxWIAWKLYeZowyzjKmgQMeRyh4gX"}

    res = requests.get(url, headers=headers).json()

    video_url = res["videos"][0]["video_files"][0]["link"]

    video = requests.get(video_url)
    open("visual.mp4","wb").write(video.content)
