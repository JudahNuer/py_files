def check_swords_for_army(number_of_swords, number_of_soldiers):
    correct_amount = number_of_swords == number_of_soldiers
    if correct_amount:
        return "correct amount"
    return "incorrect amount"