# convert the videos to mp3

import os
import subprocess

files = os.listdir("videos")
print(files)
for file in files:
    video_number = file.split(".")[0]
    file_name = file.split(".")[1]
    print(video_number,file_name)
    subprocess.run(["ffmpeg","-i", f"videos/{file}", f"audios/{video_number}_{file_name}.mp3"])

