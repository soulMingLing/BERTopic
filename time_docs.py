import os

years = []

for i in range(1, 311):

    if 1 <= i <= 35:
        year = 2012
    elif 36 <= i <= 97:
        year = 2013
    elif 98 <= i <= 144:
        year = 2014
    elif 145 <= i <= 196:
        year = 2015
    elif 197 <= i <= 207:
        year = 2016
    elif 208 <= i <= 216:
        year = 2017
    elif 217 <= i <= 240:
        year = 2018
    elif 241 <= i <= 247:
        year = 2019
    elif 248 <= i <= 254:
        year = 2020
    elif 255 <= i <= 262:
        year = 2021
    elif 263 <= i <= 274:
        year = 2022
    elif 275 <= i <= 280:
        year = 2023
    elif 281 <= i <= 288:
        year = 2024
    elif 289 <= i <= 296:
        year = 2025
    elif 297 <= i <= 310:
        year = 2026
    else:
        year = None  # 其他文件暂未指定年份
    if year is not None:
        years.append(str(year))
    else:
        print(year+"错误")
    # print(i)

sentences = []
for i in range(1, 311):
    filename = f'{i:03d}.txt'
    filepath = os.path.join('txts/大洋洲', filename)

    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
            if line.strip():
                sentences.append(years[i-1])

# 保存为 TXT 文件
with open('txts/大洋洲/年份.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sentences))

print('年份记录数：', len(sentences))