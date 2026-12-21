with open("ml/data/input.txt",encoding='utf-8')as f:
    text=f.read()

print(len(text))
print(text[:200])