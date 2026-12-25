#claude
#передал фамилию 
def sum_by_category(items):
    result = {}
    for category, amount in items:
        result[category] = result.get(category, 0) + amount
    return result

data = [("еда", 250), ("транспорт", 100), ("еда", 150),
        ("развлечения", 500), ("транспорт", 50)]

print(sum_by_category(data))
