try:
    from bs4 import BeautifulSoup
except ImportError:
    print("请先安装BeautifulSoup: pip install beautifulsoup4")
    exit(1)

# 读取HTML文件
with open('data.html', 'r', encoding='utf-8') as file:
    html_content = file.read()

# 解析HTML
soup = BeautifulSoup(html_content, 'html.parser')

# 查找所有class="wyBDIb"的div元素
divs = soup.find_all('div', class_='wyBDIb')

# 提取并打印文本
out = ""
for i, div in enumerate(divs, 1):
    text = div.get_text(strip=True)
    print(f"{i}. {text}")
    out += text + '\n'

with open('data.txt', 'w', encoding='utf-8') as file:
    file.write(out)
