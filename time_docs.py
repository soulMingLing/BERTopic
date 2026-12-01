import os

years = []

for i in range(1, 273):

    if 1 <= i <= 50:
        year = 2012
    elif 51 <= i <= 70:
        year = 2013
    elif 71 <= i <= 100:
        year = 2014
    else:
        year = None  # 其他文件暂未指定年份
    if year is not None:
        years.append(str(year))
    else:
        print("错误")

# 保存为 TXT 文件
with open('年份.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(years))

print('年份记录数：', len(years))