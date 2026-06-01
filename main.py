from pytubefix import YouTube,Playlist
from pytubefix.cli import on_progress
try:
    while True:
      print("Enter what you want to download 1.video\n2.audio\n3.playlist")
      media=int(input("Enter choice:"))
      url=input("Enter url :")
    
      print("Enter your Choice of Video resolution :\n1.1080p\n2.720p\n3.480p\n4.360p")
      r=int(input("Enter resolution :"))
      yt = YouTube(url, on_progress_callback=on_progress)
      print(yt.title)

      match media:
         case 1:
            
            if r=="1":
              r="1080p"
            elif r== "2":
              r= "720p"
            elif r == "3":
              r ="480p"
            elif r=="4":
              r="360p"
            yt = YouTube(url, on_progress_callback=on_progress)
            print(yt.title)
            ys = yt.streams.get_by_resolution(r)
            ys.download()
         case 2:
            yt = YouTube(url, on_progress_callback=on_progress)
            print(yt.title)
            ys = yt.streams.get_audio_only()
            ys.download()
         case 3:
           pl = Playlist(url)
           for video in pl.videos: 
               ys = video.streams.get_highest_resolution()
               ys.download()
         case _:
          print("Invalid choice!")
except Exception as e:
  print(e)
