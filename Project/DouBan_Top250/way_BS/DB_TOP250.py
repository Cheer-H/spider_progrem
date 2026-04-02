import random
import requests
import time
from bs4 import BeautifulSoup
import csv


URL = "https://movie.douban.com/top250"
My_header = {
        "User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
        "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language":"zh-CN,zh;q=0.9,en;q=0.8",
        "Accept-Encoding":"gzip, deflate, br",
        "Connection":"keep-alive",
        "Upgrade-Insecure-Requests":"1",
        "Referer":"https://www.douban.com/",
        "Host": "movie.douban.com",  # 添加Host
        "DNT": "1",  # 不要追踪
    }

def es_datafile():
    with open('data.csv', 'w', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Name','Other','Type','Remark','Quote','Img'])


def html_data(html):
    with open('data.html', 'a', encoding ='utf-8') as f:
        f.write(html)


def  get_html(My_header):
    session = requests.Session()
    for i in range(0,250,25):
        URL = f'https://movie.douban.com/top250?start={i}'
        res = session.get(URL, headers=My_header)
        html = res.text
        if res.status_code == 200:
            html_data(html)
        else:
            print(res.status_code)
        print(f'{i:04d}-{i+25:04d}---爬取成功')
        time.sleep(random.randint(0,5))

def analyse_html():
    with open('data.html', 'r', encoding='utf-8') as F:
        data = F.read()
    bs = BeautifulSoup(str(data),'html')
    





if __name__ == "__main__":
    # html = get_html(My_header)
    # es_datafile()
    analyse_html()
