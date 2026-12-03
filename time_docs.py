import os

# ==================================================
# 年份区间来源：txts/说明文件/圣保罗页报_年份编号对照.txt
# 圣保罗页报 31 篇，区间含首尾，2012–2026 之间 2019、2024 无文章
# ==================================================

years = []

for i in range(1, 32):

    if 1 <= i <= 1:
        year = 2012
    elif 2 <= i <= 8:
        year = 2013
    elif 9 <= i <= 11:
        year = 2014
    elif 12 <= i <= 13:
        year = 2015
    elif 14 <= i <= 15:
        year = 2016
    elif 16 <= i <= 16:
        year = 2017
    elif 17 <= i <= 20:
        year = 2018
    elif 21 <= i <= 21:
        year = 2020
    elif 22 <= i <= 23:
        year = 2021
    elif 24 <= i <= 26:
        year = 2022
    elif 27 <= i <= 29:
        year = 2023
    elif 30 <= i <= 30:
        year = 2025
    elif 31 <= i <= 31:
        year = 2026
    else:
        year = None  # 其他文件暂未指定年份
    if year is not None:
        years.append(str(year))
    else:
        print(year+"错误")
    # print(i)

sentences = []
for i in range(1, 32):
    filename = f'{i:03d}.txt'
    filepath = os.path.join('txts/葡语', filename)

    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
            if line.strip():
                sentences.append(years[i-1])

# 保存为 TXT 文件
with open('txts/葡语/年份.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sentences))

print('年份记录数：', len(sentences))
