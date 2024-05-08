from collections import Counter
from wordcloud import WordCloud # type: ignore
import matplotlib.pyplot as plt

with open("D:\python文件\西游记.txt",'r',encoding='utf-8')as file:
    text=file.read()
word_counts=Counter(text.split())
wordcloud=WordCloud(width=800,hight=400,background_color='white').generate_from_frequencies(word_counts)
plt.figure(figsize=(10,5))
plt.imshow(wordcloud,interpolation='billnear')
plt.axis('off')
plt.show()

