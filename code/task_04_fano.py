from itertools import product

codes = {"А": "0", "Б": "10", "В": "110", "Г": "111"}

# Прямое условие Фано: ни одно кодовое слово не префикс другого
prefix_ok = all(
    not (a != b and wb.startswith(wa))
    for a, wa in codes.items() for b, wb in codes.items()
)
print("прямое Фано:", prefix_ok)  # True

# Обратное условие Фано: ни одно слово не суффикс другого
suffix_ok = all(
    not (a != b and wb.endswith(wa))
    for a, wa in codes.items() for b, wb in codes.items()
)
print("обратное Фано:", suffix_ok)  # False: 0 - конец слов 110 / 10

# Декодирование сообщения слева направо
def decode(msg, codes):
    out, i = [], 0

    while i < len(msg):
        for ch, w in codes.items():
            if msg.startswith(w, i):
                out.append(ch)
                i += len(w)
                break
        else:
            return None  # не разобралось

    return "".join(out)

msg = "1110110110"
print(f"декодирую {msg}:", decode(msg, codes))  # ГАВВ

# Поиск минимального свободного слова для новой буквы
taken = ["0", "100", "101", "110"]
found = None
for L in range(1, 6):
    for w in map("".join, product("01", repeat=L)):
        if w in taken:
            continue

        if all(not c.startswith(w) and not w.startswith(c) for c in taken):
            found = w
            break

    if found:
        break

print("код для Д (0/100/101/110):", found)  # 111
