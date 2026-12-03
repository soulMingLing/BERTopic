import os

years = []

for i in range(1, 868):

    if 1 <= i <= 50:
        year = 2016
    elif 51 <= i <= 110:
        year = 2017
    elif 111 <= i <= 145:
        year = 2018
    elif 146 <= i <= 180:
        year = 2019
    elif 181 <= i <= 225:
        year = 2020
    elif 226 <= i <= 273:
        year = 2021
    elif 274 <= i <= 339:
        year = 2022
    elif 340 <= i <= 493:
        year = 2023
    elif 494 <= i <= 622:
        year = 2024
    elif 623 <= i <= 747:
        year = 2025
    elif 748 <= i <= 867:
        year = 2026
    else:
        year = None  # 其他文件暂未指定年份
    if year is not None:
        years.append(str(year))
    else:
        print(year+"错误")
    # print(i)

sentences = []
for i in range(1, 868):
    filename = f'{i:03d}.txt'
    filepath = os.path.join('txts/中文（代表本国立场）', filename)

    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
                sentences.append(years[i-1])

# 保存为 TXT 文件
with open('txts/中文（代表本国立场）/年份.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sentences))

print('年份记录数：', len(sentences))