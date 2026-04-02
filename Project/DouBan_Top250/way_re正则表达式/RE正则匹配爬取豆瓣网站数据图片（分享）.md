# RE正则匹配爬取豆瓣网站数据图片（分享）

#### 代码（部分注释自行打开）：

```python
import requests
import re
import csv
import time


My_header = {复制你的UA}

def get_html(header):
    with open("DB_html.html", 'w', encoding="utf-8") as f:
            for i in range(0,251,25):
                URL = f"https://movie.douban.com/top250?start={i}&filter="
                res = requests.get(URL,headers = header)
                f.write(res.text)
                print(f"GET-{i}-了----------------")
                print(requests.status_codes)
                print(URL)
                time.sleep(1.5)




    # return res.text

def get_local_html():
    with open("DB_html.html", "r", encoding ="utf-8") as f:
        html = f.read()
        return html
#

# print(html)

def get_data(html):

    pattern_name = re.compile('<div class="hd">.*?<span class="title">(.*?)</span>',re.DOTALL)
    data_name = re.findall(pattern_name,html)

    pattern_other = re.compile('.*?<span class="other">(.*?)</span>')
    data1 = re.findall(pattern_other, html)
    data_other = re.sub(r"&nbsp[;/]|/|\s",'',str(data1))

    pattern_type = re.compile('<div class="bd">.*?<br>(.*?)</p>',re.DOTALL)
    data2 = re.findall(pattern_type,html)
    data_type = re.sub(r'&nbsp|\s|/|\\n|;','',str(data2))

    pattern_remark = re.compile('<div class="info">.*?<div class="bd">.*?<span>(.*?)</span>',re.DOTALL)
    data_remark = re.findall(pattern_remark,html)

    pattern_quote_f = re.compile('<li>.*?<div class="item">(.*?)</li>',re.DOTALL)
    data_quote_f = re.findall(pattern_quote_f, html)
    pattern_quote = re.compile('<p class="quote">.*?<span>(.*?)</span>',re.DOTALL)
    data_quote = []
    for i in data_quote_f:
        # print(i)
        # print(re.findall(pattern_quote,i))
        # print(type(i))
        if len(re.findall(pattern_quote,i)) == 0:
            data_quote.append("无数据")
        else:
            data = re.findall(pattern_quote,i)
            # print(data)
            data_quote.append(data[0])
        #
        #
    # print(data_quote)

    pattern_img = re.compile('<div class="bd">.*?<div class="pic">.*?src="(.*?)"',re.DOTALL)
    data_img = re.findall(pattern_img,html)
    return data_name,eval(data_other),eval(data_type),data_remark,data_quote,data_img



def save_file():
    with open("DB_TOP.csv", 'w', newline='', encoding ="utf-8") as F:
        writer = csv.writer(F)
        writer.writerow(['Name','Other','Type','Remark','Quote','Img'])

def save_data(data_name,data_other,data_type,data_remark,data_quote,data_img):
    for i in range(0,250,1):

        with open("DB_TOP.csv", 'a', newline='', encoding ="utf-8") as F:
            writer = csv.writer(F)
            try:
                writer.writerow([data_name[i],data_other[i],data_type[i],data_remark[i],data_quote[i],data_img[i]])
            except:
                writer.writerow([data_name[i],data_other[i],data_type[i],data_remark[i],data_quote[i],data_img[i]])

def get_img(data_name,data_img):
    num = 0
    for i in data_img:
        with open(f"img/{data_name[num]}.jpg", 'wb') as F:
            img = requests.get(i, My_header).content
            F.write(img)
        num = num + 1

if __name__ == '__main__':
    # html = get_html(My_header)
    html = get_local_html()
    save_file()
    data_name, data_other, data_type, data_remark, data_quote, data_img = get_data(html)
    # save_data(data_name,data_other,data_type,data_remark,data_quote,data_img)


```

#### 数据效果图：

![](C:\Users\Cheer\Pictures\Screenshots\屏幕截图 2025-09-28 224159.png)

![](C:\Users\Cheer\Pictures\Screenshots\屏幕截图 2025-09-28 224519.png)

*****不足的地方望指正

