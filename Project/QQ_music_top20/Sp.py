import re
import requests
import csv
from bs4 import BeautifulSoup

def Get_pages():
    headers = {'User-Agent':"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"}
    response = requests.get("https://y.qq.com/n/ryqq/toplist/52",headers=headers)
    if response.status_code == 200:
        html = response.text
        return html
html = Get_pages()


with open("song.csv", 'w', newline='', encoding='utf-8') as music_file:
    writer = csv.writer(music_file)
    writer.writerow(['排名','歌曲','演唱','时长'])

def saving_song(song):
    with open('song.csv', 'a', newline='', encoding='utf-8') as file:
        file_writer = csv.writer(file)
        file_writer.writerow([song.get('排名'),song.get('歌曲'),song.get('演唱'),song.get('时长')])
#
# pattern = re.compile(
#         '<li>.*?songlist__item.*?songlist__number.*?">(.*?)</div>.*?<img.*?alt="(.*?)".*?<a.*?playlist__author.*?title="(.*?)".*?<div.*?songlist__time">(.*?)</div>.*?</li>',re.S
# )
# # pattern=re.compile(
# #         '<li>.*?songlist__item.*?songlist__number.*?">(.*?)</div>.*?<img.*?alt="(.*?)".*?<a.*?playlist__author.*?title="(.*?)".*?<div.*?songlist__time">(.*?)</div>.*?</li>',re.S
# #     )
#
# items = re.findall(pattern,html)

bs = BeautifulSoup(html,"html.parser")
song_list = bs.find('ul',class_='songlist__list').descendants
for i in song_list:
    if i.name == 'li':
        song = {
            '排名':i.find('div',class_='songlist__number').text,
            '歌曲':i.find('img').get('alt'),
            '演唱':i.find('a',class_='playlist__author').text,
            '时长':i.find('div',class_='songlist__time').text,
        }
        saving_song(song)
# print(song_list)


# for item in items:
#     song = {
#         '排名':item[0],
#         '歌曲':item[1],
#         '演唱':item[2],
#         '时长':item[3],
#     }
#     saving_song(song)

