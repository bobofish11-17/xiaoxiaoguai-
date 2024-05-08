# 只需要使用 matplotlib
from collections import Counter
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

# 读取《西游记》文本文件
with open('D:\python文件\西游记.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# 使用 Counter 统计词频
word_counts = Counter(text.split())

# 读取自定义的图片
custom_mask = np.array(Image.open("custom_image.png"))

# 创建词云对象并生成词云，设置形状为自定义的图片
wordcloud = WordCloud(width=800, height=400, background_color='white', mask=custom_mask).generate_from_frequencies(word_counts)

# 显示词云
plt.figure(figsize=(10, 10))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()