from lxml import etree

f = open('一个恶心的网站_猪八戒.html','r',encoding='utf-8')
html = f.read()
f.close()

code = etree.HTML(html)

data = code.xpath("//div[@class='search-result-list-service']/div")

# print(data)

for i in data:
    money = i.xpath(".//div[@class='price']/span/text()")[0]
    title_data = i.xpath(".//div[@class='name-pic-box']/a/span/text()")
    title = []
    for j  in title_data:
        # print(j.split())
        if j.split():
            title = j.split()[0]
    # print(title)
    h = i.xpath(".//div[@class='name-pic-box']/a/@href")[0]
    shop = i.xpath(".//div[@class='shop-info text-overflow-line']/text()")[0]

    print(money,title,h,shop,end='\n')

# money_data = data.xpath("//div[@class='price']/span[1]/text()")
# title_data = data.xpath("//div[@class='name-pic-box']/a/span/text()")
#
#
#
# length = len(title_data)
# for j in range(length):
#     data = title_data[j].split()
#     if data:
#         title_ = data[0]
#         print(money_data[j],title_)



