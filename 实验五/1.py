import jieba
txt=open(r"D:\西游记.txt","rb").read()
excludes={"一个","哪里","怎么","我们","不知","两个","只见","不是","不敢","如何"}
words=jieba.lcut(txt)
counts={}
for word in words:
    if len(word)==1:
        (    )
    elif word == "行者" or word=="大圣" or word=="老孙":
        rword="悟空"
    elif word=="师父" or word=="三藏" or word=="长老":
        rword="唐僧"
    elif word=="悟净" or word=="沙和尚":
        rword="沙僧"
    else:
        rword=word
    counts[rword]=counts.get(rword,0)+1
for word in excludes:
    del counts[word]
items=list(counts.items())
items.sort(   )
(  )
