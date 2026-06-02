from storage import load_data, save_data


def sell(name, qty, date):
    if qty <= 0:
        raise ValueError("销售数量必须大于0")

    data = load_data()
    if name not in data["items"]:
        raise ValueError(f"商品 '{name}' 不存在")

    item = data["items"][name]
    current_stock = item["stock"]
    if current_stock < qty:
        diff = qty - current_stock
        raise ValueError(f"库存不足！当前库存：{current_stock}，缺少：{diff}")

    item["stock"] -= qty
    revenue = qty * item["price"]
    cost = qty * item["cost"]
    profit = revenue - cost

    data["transactions"].append({
        "type": "sell",
        "item": name,
        "qty": qty,
        "date": date,
        "revenue": revenue,
        "cost": cost,
        "profit": profit
    })
    save_data(data)

    new_stock = item["stock"]
    print(f"已销售：{name} x{qty}")
    print(f"销售额：{revenue / 100:.2f} 元")
    print(f"毛利：{profit / 100:.2f} 元")
    print(f"剩余库存：{new_stock}")


def monthly_profit(month):
    data = load_data()
    total_revenue = 0
    total_cost = 0

    for tx in data["transactions"]:
        if tx["type"] == "sell" and tx["date"].startswith(month):
            total_revenue += tx["revenue"]
            total_cost += tx["cost"]

    total_profit = total_revenue - total_cost

    print(f"{month} 销售统计：")
    print("-" * 40)
    print(f"总销售额：{total_revenue / 100:.2f} 元")
    print(f"进货成本：{total_cost / 100:.2f} 元")
    print(f"毛利：{total_profit / 100:.2f} 元")
