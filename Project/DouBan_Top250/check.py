import requests
import time
import random
from bs4 import BeautifulSoup

URL = "https://movie.douban.com/top250"


def get_headers():
    """动态生成请求头"""
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15"
    ]

    return {
        "User-Agent": random.choice(user_agents),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Referer": "https://www.douban.com/",  # 修改Referer为豆瓣首页
    }


def get_html(url, headers, timeout=10, max_retries=3):
    """获取HTML内容，支持重试机制"""
    for attempt in range(max_retries):
        try:
            print(f"第 {attempt + 1} 次尝试...")

            # 添加随机延迟
            if attempt > 0:
                delay = random.uniform(2, 5)
                print(f"等待 {delay:.2f} 秒后重试...")
                time.sleep(delay)

            # 使用Session保持会话
            session = requests.Session()
            response = session.get(
                url,
                headers=headers,
                timeout=timeout,
                allow_redirects=True  # 允许重定向
            )

            print(f"状态码: {response.status_code}")

            if response.status_code == 200:
                print("✅ 请求成功")
                return response.text
            elif response.status_code == 403:
                print("❌ 403 Forbidden - IP可能被封禁")
            elif response.status_code == 418:
                print("❌ 418 - 被识别为爬虫")
                # 更换User-Agent重试
                headers = get_headers()
            elif response.status_code == 429:
                print("⚠️ 429 - 请求过于频繁")
                time.sleep(10)  # 长时间等待
            else:
                print(f"❓ 异常状态码: {response.status_code}")

        except requests.exceptions.Timeout:
            print("⏰ 请求超时")
        except requests.exceptions.ConnectionError:
            print("🔌 连接错误")
        except requests.exceptions.RequestException as e:
            print(f"❌ 请求异常: {e}")
        except Exception as e:
            print(f"💥 未知错误: {e}")

    print(f"经过 {max_retries} 次尝试后仍然失败")
    return None


def ana_html(html):
    """解析HTML内容"""
    if not html:
        print("没有HTML内容可解析")
        return

    try:
        soup = BeautifulSoup(html, 'html.parser')

        # 检查是否被重定向到验证页面
        if "验证" in html or "verify" in html.lower():
            print("🚫 触发了验证页面，需要人工干预")
            return

        # 解析电影信息
        movies = []
        items = soup.find_all('div', class_='item')

        for item in items:
            title_elem = item.find('span', class_='title')
            rating_elem = item.find('span', class_='rating_num')

            if title_elem and rating_elem:
                movie = {
                    'title': title_elem.get_text().strip(),
                    'rating': rating_elem.get_text().strip()
                }
                movies.append(movie)

        print(f"🎬 成功解析到 {len(movies)} 部电影")
        for movie in movies[:3]:  # 只显示前3部
            print(f"   {movie['title']} - 评分: {movie['rating']}")

    except Exception as e:
        print(f"解析HTML时出错: {e}")


if __name__ == "__main__":
    print("开始爬取豆瓣电影Top250...")

    # 获取动态请求头
    headers = get_headers()
    print(f"使用的User-Agent: {headers['User-Agent']}")

    # 获取HTML
    html = get_html(URL, headers)

    if html:
        print("成功获取HTML内容")
        # 解析HTML
        ana_html(html)
    else:
        print("获取HTML内容失败")
        print("\n建议解决方案:")
        print("1. 等待一段时间后再试（IP可能被封）")
        print("2. 使用代理IP")
        print("3. 检查网络连接")
        print("4. 手动访问网站确认是否需验证")