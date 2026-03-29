import subprocess

# ضع هنا الرابط ديالك
M3U8_URL = "YOUR_M3U8_LINK"
STREAM_KEY = "YOUR_STREAM_KEY"

# أمر ffmpeg
command = [
    "ffmpeg",
    "-re",
    "-i", M3U8_URL,
    "-c:v", "libx264",
    "-preset", "veryfast",
    "-maxrate", "3000k",
    "-bufsize", "6000k",
    "-pix_fmt", "yuv420p",
    "-g", "50",
    "-c:a", "aac",
    "-b:a", "128k",
    "-ar", "44100",
    "-f", "flv",
    f"rtmps://live-api-s.facebook.com:443/rtmp/{STREAM_KEY}"
]

# تشغيل الأمر
process = subprocess.Popen(command)

# انتظار انتهاء البث
process.wait()
