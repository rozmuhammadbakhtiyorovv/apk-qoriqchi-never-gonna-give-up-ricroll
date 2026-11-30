import time
import webbrowser

URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1"
COUNT = 10

for _ in range(COUNT):
    webbrowser.open_new_tab(URL)
    time.sleep(0.7)
