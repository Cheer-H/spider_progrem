import re
import requests
from bs4 import BeautifulSoup
import csv

from pandas.core.common import not_none

URL = "https://www.kugou.com/yy/rank/home/1-8888.html?from=rank"
my_Header = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0",
    "accept":"text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-"
}

def get_html(URL,headers):
    html = requests.get(URL,headers=headers)
    return html.text
html = get_html(URL,my_Header)

def ana_songs(html):
    bs = BeautifulSoup(html,"html.parser")
    songs_data = bs.find('div',class_ = "pc_temp_songlist").ul
    return songs_data
song_data = ana_songs(html)



def save_songs(songs_data):
    with open ("data.csv", 'a', newline  ="", encoding ="utf-8") as f:
        fw = csv.writer(f)
        fw.writerow([songs_data.get('ID'),songs_data.get('Author-Name'),songs_data.get('Time')])



if __name__ == "__main__":
    with open("data.csv", "w", newline ="", encoding ="utf-8") as f:
        fr = csv.writer(f)
        fr.writerow(['ID',"Author-Name","Time"])


    x = 0
    for i in song_data:
        if i.name == 'li':
            x = x + 1
            a = str(i.find("span",class_ = "pc_temp_time").text)
            b = re.compile(r"\s+")
            time = re.sub( b,'',a)
            songs = {
                "ID"  :  x,
                "Author-Name":  i.find("a", class_="pc_temp_songname").get("title"),
                "Time":  time
            }
            # print(songs)
            save_songs(songs)


