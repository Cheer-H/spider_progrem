import requests
import re
from bs4 import BeautifulSoup

def baidu_image_page(keyword: str = "剑来", limit: int = 30):
    """抓取百度图片搜索网页版，解析出缩略图 URL 列表"""
    url = "https://image.baidu.com/search/index"

    params = {
        "tn": "baiduimage",
        "word": keyword,
        "ie": "utf-8",
        "pn": 0,          # 从第 0 张开始
        "rn": limit,      # 一次取多少张
        "gsm": "1e",
    }

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/115.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Referer": "https://image.baidu.com/",
    }

    resp = requests.get(url, params=params, headers=headers, timeout=10)
    resp.raise_for_status()

    # 1. 先判断是不是被反爬
    if "安全验证" in resp.text or resp.url.startswith("https://wappass.baidu.com"):
        raise RuntimeError("触发百度安全验证，请换 IP 或使用 Selenium。")

    # 2. 用 BeautifulSoup 解析
    soup = BeautifulSoup(resp.text, "lxml")

    # 3. 百度把缩略图地址藏在一个自定义属性里，例如 data-imgurl
    #    也有一部分在 script 里用 var imgList = {...} 存放
    thumb_list = []

    # 方法 A：直接提取 <img data-imgurl="...">
    for img in soup.select("img[data-imgurl]"):
        thumb_list.append(img["data-imgurl"])

    # 方法 B：正则兜底，把 JSON 里的 objURL 也提出来
    json_urls = re.findall(r'"objURL":"(.*?)"', resp.text)
    thumb_list += [u.encode("utf-8").decode("unicode_escape") for u in json_urls]

    # 去重并返回
    return list(dict.fromkeys(thumb_list))[:limit]


# ------------------- 运行演示 -------------------
if __name__ == "__main__":
    urls = baidu_image_page("剑来", 20)
    for u in urls:
        print(u)