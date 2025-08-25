import yt_dlp

def download_youtube_video():
    url = input("Enter YouTube video link: ")

    try:
        # Ask for volume adjustment
        volume = input("\n🎚️ Enter volume multiplier (e.g. 1.0 = normal, 1.5 = 150%, 0.5 = 50%): ")
        if not volume:
            volume = "1.0"

        # yt-dlp options
        ydl_opts = {
            'format': 'bestvideo+bestaudio/best',   # ensures both video+audio
            'merge_output_format': 'mp4',           # force mp4 output
            'outtmpl': '%(title)s.%(ext)s',
            'postprocessor_args': [
                '-c:v', 'copy',                    # keep original video
                '-c:a', 'aac',                     # re-encode audio (needed for volume filter)
                '-filter:a', f'volume={volume}'    # apply volume adjustment
            ],
        }

        print("\n📥 Downloading with video+audio and volume adjustment...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("✅ Download completed with adjusted volume!")

    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    download_youtube_video()
