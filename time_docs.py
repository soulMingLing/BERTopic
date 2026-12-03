import os

years = []

for i in range(1, 106):

    if 1 <= i <= 1:
        year = 2012
    elif 2 <= i <= 13:
        year = 2013
    elif 14 <= i <= 20:
        year = 2014
    elif 21 <= i <= 33:
        year = 2015
    elif 34 <= i <= 48:
        year = 2016
    elif 49 <= i <= 60:
        year = 2017
    elif 61 <= i <= 67:
        year = 2018
    elif 68 <= i <= 72:
        year = 2019
    elif 73 <= i <= 75:
        year = 2020
    elif 76 <= i <= 78:
        year = 2021
    elif 79 <= i <= 88:
        year = 2022
    elif 89 <= i <= 91:
        year = 2023
    elif 92 <= i <= 99:
        year = 2024
    elif 100 <= i <= 102:
        year = 2025
    elif 103 <= i <= 105:
        year = 2026
    else:
        year = None  # 其他文件暂未指定年份
    if year is not None:
        years.append(str(year))
    else:
        print(year+"错误")
    # print(i)

sentences = []
for i in range(1, 106):
    filename = f'{i:03d}.txt'
    filepath = os.path.join('txts/俄语', filename)

    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
                sentences.append(years[i-1])

# 保存为 TXT 文件
with open('txts/俄语/年份.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sentences))

print('年份记录数：', len(sentences))