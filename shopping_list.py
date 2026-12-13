FILE_NAME = "shopping_cart.txt"
def load_items():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            cart = f.read().splitlines()
            return cart
    except FileNotFoundError:
        return []
def save_item(item):
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(item + "\n")
def delete_item(item):
    editable_cart = load_items()
    if item in editable_cart:
        editable_cart.remove(item)
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for i in editable_cart:
                f.write(i + "\n")
            return True
    else:    
        return False
            
while True:
    try:
        choose = int(input("0 - Выход\n1 - Добавить товар\n2 - Показать список товаров\n3 - Удалить товар\n> "))
    except ValueError:
        print("Введите цифру (0, 1, 2, 3)")
        continue
    if choose == 1:
        save_item(input("Введите наименование: "))
    elif choose == 2:
        list_of_items = load_items()
        if len(list_of_items) == 0:
            print("Корзина пуста")
        else:
            for i in list_of_items:
                print(i)
    elif choose == 3:
        if delete_item(input("Введите точное название товара: ")):
            print("Товар удален")
        else:
            print("Товар для удаления не найден")
    elif choose == 0:
        break