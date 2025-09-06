import requests
from lxml import etree

url = 'https://www.banxia.la/books/221082/39208294.html'
headers = {
    'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'
}

while True:
    resp = requests.get(url, headers = headers)
    resp.encoding = 'utf-8'

    e = etree.HTML(resp.text)
    info = e.xpath('string(//div[@id="nr1"])')
    head = e.xpath('string(//h1[@id="nr_title"])')
    # print(info + '\n\n')

    with open('全知讀者視角.txt', 'a') as f:
        f.write(info + '\n\n')
    print(f'「{head} 」下載完成')
    
    if url == 'https://www.banxia.la{/books/221082/48894544.html}':
        print('結束下載:)')
        break
    if url == 'https://www.banxia.la/books/221082/39208294.html':
        url = f'https://www.banxia.la{e.xpath('//div/article/nav/ul/li/a/@href')[0]}'
    else:
        url = f'https://www.banxia.la{e.xpath('//div/article/nav/ul/li[2]/a/@href')[0]}'