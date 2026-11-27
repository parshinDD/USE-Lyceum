from itertools import product

S, L = "АЕИОУ", 4  # алфавит (порядок = порядок нумерации) и длина

words = [''.join(w) for w in product(S, repeat=L)]
print("всего слов:", len(words))  # 625 = 5^4

# Слово по номеру: на 125-м месте?
print("125-е место:", words[124])  # АУУУ

# Номер слова: где стоит УИЕА?
print("УИЕА на месте:", words.index("УИЕА") + 1)  # 556

# Ручной способ блоками (сверка): УАЕИ
blocks = {ch: i for i, ch in enumerate(S)}  # А=0, Е=1, И=2, О=3, У=4

w = "УАЕИ"
before = blocks[w[0]] * 5 ** (L - 1)  # 4 полных блока до У
inside = (blocks[w[1]] * 5 + blocks[w[2]]) * 5 + blocks[w[3]]  # хвост как число

print("ручной расчет УАЕИ:", before + inside + 1, "место")  # 508
print("сверка перебором:", words.index("УАЕИ") + 1)  # 508

# Границы блоков
print("первое слово:", words[0]) # АААА
print("последнее:", words[-1]) # УУУУ
print("последнее блока А:", words.index("АУУУ") + 1, "место")  # 125

# Ограничение: не более одной А
print("не более одной А:", sum(1 for x in words if x.count("А") <= 1))  # 512

# Ограничение: буквы не повторяются (длина 5)
ok = [x for x in map("".join, product(S, repeat=5)) if len(set(x)) == 5]
print("без повторений, длина 5:", len(ok))  # 120 = 5!

# Ограничение: запрет сочетания АУ (длина 3)
w3 = map("".join, product(S, repeat=3))
print("без АУ, длина 3:", sum(1 for x in w3 if "АУ" not in x))  # 115
