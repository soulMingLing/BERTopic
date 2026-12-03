import os

years = []

for i in range(1, 1072):

    if 1 <= i <= 110:
        year = 2012
    elif 111 <= i <= 311:
        year = 2013
    elif 312 <= i <= 461:
        year = 2014
    elif 462 <= i <= 608:
        year = 2015
    elif 609 <= i <= 662:
        year = 2016
    elif 663 <= i <= 697:
        year = 2017
    elif 698 <= i <= 746:
        year = 2018
    elif 747 <= i <= 766:
        year = 2019
    elif 767 <= i <= 788:
        year = 2020
    elif 789 <= i <= 801:
        year = 2021
    elif 802 <= i <= 831:
        year = 2022
    elif 832 <= i <= 879:
        year = 2023
    elif 880 <= i <= 943:
        year = 2024
    elif 944 <= i <= 991:
        year = 2025
    elif 992 <= i <= 1071:
        year = 2026
    else:
        year = None  # 其他文件暂未指定年份
    if year is not None:
        years.append(str(year))
    else:
        print(year+"错误")
    # print(i)

sentences = []
for i in range(1, 1072):
    filename = f'{i:04d}.txt'
    filepath = os.path.join('txts/英语', filename)

    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
                sentences.append(years[i-1])

# 保存为 TXT 文件
with open('txts/英语/年份.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sentences))

print('年份记录数：', len(sentences))