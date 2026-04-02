import requests
from bs4 import BeautifulSoup
import csv
import re

URL = "https://music.163.com/discover/toplist?id=19723756"
my_header = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
             }

def get_html(url, my_headers):
    res = requests.get(url,headers = my_headers)
    if res.status_code == 200:
        return res.text


def get_sings(html):
    bs = BeautifulSoup(html,"html.parser")
    sings = bs.find("ul",class_ = "f-hide")
    return sings


def get_song(html):
    html_str = str(html)
    pattern = re.compile(r'<li><a href="/song\?id=(.*?)">(.*?)</a></li>')
    song = re.findall(pattern,html_str)
    # print(song)
    return song


def save_text(songs_data):
    with open("data.csv", 'a', newline='', encoding ="utf-8") as f:
        writer = csv.writer(f)
        for data in songs_data:
            writer.writerow([data[0],data[1]])

def save_data(songs_data):
    for data in songs_data:
        url = f"https://music.163.com/song/media/outer/url?id={data[0]}"
        song_data = requests.get(url,my_header).content
        # print(data)
        # print(url)
        with open(f"music_data/{data[1]}.mp3","wb") as f:
            f.write(song_data)


if __name__ == "__main__":
    with open("data.csv", 'w', newline='', encoding ="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(['ID','NAME'])

    html = get_html(URL, my_header)
    sing_html = get_sings(html)
    song_data =  get_song(sing_html)
    # print(song_data)
    save_text(song_data)
    save_data(song_data)


# Url_data = 'https://music.163.com/song/media/outer/url?id='







