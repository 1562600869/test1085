from storage import load_data, save_data

VALID_CATEGORIES = {"书写", "绘画", "办公", "纸张", "其他"}


def validate_category(category):
    if category not in VALID_CATEGORIES:
        raise ValueError(f"类别必须是以下之一：{', '.join(sorted(VALID_CATEGORIES))}")


def add_item(name, category, stock, price, cost):
    validate_category(category)
    if stock < 0:
        raise ValueError("库存数量不能为负数")
    if price <= 0:
        raise ValueError("售价必须为正整数")
    if cost <= 0:
        raise ValueError("进货价必须为正整数")

    data = load_data()
    if name in data["items"]:
        raise ValueError(f"商品 '{name}' 已存在")

    data["items"][name] = {
        "category": category,
        "stock": stock,
        "price": price,
        "cost": cost
    }
    save_data(data)
    print(f"已添加商品：{name}")
    print(f"  类别：{category}")
    print(f"  库存：{stock}")
    print(f"  售价：{price / 100:.2f} 元")
    print(f"  进货价：{cost / 100:.2f} 元")


def restock(name, qty, date):
    if qty <= 0:
        raise ValueError("补货数量必须大于0")

    data = load_data()
    if name not in data["items"]:
        raise ValueError(f"商品 '{name}' 不存在")

    data["items"][name]["stock"] += qty

    data["transactions"].append({
        "type": "restock",
        "item": name,
        "qty": qty,
        "date": date
    })
    save_data(data)

    new_stock = data["items"][name]["stock"]
    print(f"已补货：{name} +{qty}")
    print(f"当前库存：{new_stock}")


def low_stock(threshold):
    data = load_data()
    low_items = [
        (name, info)
        for name, info in data["items"].items()
        if info["stock"] < threshold
    ]

    if not low_items:
        print(f"没有库存低于 {threshold} 的商品")
        return

    print(f"库存低于 {threshold} 的商品：")
    print("-" * 40)
    for name, info in sorted(low_items, key=lambda x: x[1]["stock"]):
        print(f"{name:10}  库存：{info['stock']:3}  类别：{info['category']}")
