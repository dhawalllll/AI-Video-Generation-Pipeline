from moviepy import VideoFileClip, AudioFileClip

def build_video():
    video = VideoFileClip("visual.mp4")
    audio = AudioFileClip("voice.mp3")

    final = video.with_audio(audio)
    final.write_videofile("final_video.mp4")
    