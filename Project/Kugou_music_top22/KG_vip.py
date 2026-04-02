import requests
import time
import hashlib
import re

# URL = "https://www.kugou.com/mixsong/clt0yi30.html"
URL = "https://wwwapi.kugou.com/play/songinfo"
headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
"accept":"text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-"
           }
client_time = str(int(time.time() * 1000))
params = {
    'srcappid':'2919',
    'clientver':'20000',
    'clienttime':'1759404507281',
    'mid':'148e0dd05d57f5b52138fb07bdac1146',
    'uuid':'148e0dd05d57f5b52138fb07bdac1146',
    'dfid':'3Mq0K31vw1Bq4bm34Z2bVURX',
    'appid':'1014',
    'platid':'4',
    'encode_album_audio_id':'clt0yi30',
    'token':'119860cd434628f15e5c4a910b02373492b133413a6b41bd6c050a10a087fc68',
    'userid':'2409990437',
    'signature':'21238c23f0aba0f7d4927ee58b1eb543',
}

res = requests.get(url = URL,params=params,headers = headers)
json_data = res.json()

print(type(json_data))
data = json_data['data']
data_name = data['audio_name']
data_url = data['play_url']

data_vip_music = requests.get(url = data_url,params=params,headers = headers).content

with open(f"data_vip/{data_name}.mp3",'wb') as F:
    F.write(data_vip_music)
# print(json)
# print(res.status_code)

