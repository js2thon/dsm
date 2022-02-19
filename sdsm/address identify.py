
def check_bank_card(card_num):
    total = 0
    card_num_length = len(card_num)
    if card_num_length <= 11:
        return ('非法输入', card_num)
    for item in range(1, card_num_length + 1):
        t = int(card_num[card_num_length - item])
        if item % 2 == 0:
            t *= 2
            total += t if t < 10 else t % 10 + t // 10
        else:
            total += t
    if total % 10 == 0:
            return ('银行卡',card_num)
    else:
            return ('非法输入', card_num)

print(check_bank_card('62148312112187031135'))
print(check_bank_card('18'))