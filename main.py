import argparse
import sys
from inventory import add_item, restock, low_stock, VALID_CATEGORIES
from sales import sell, monthly_profit


def main():
    parser = argparse.ArgumentParser(description="文具店库存和销售记录工具")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add-item", help="添加商品")
    add_parser.add_argument("name", help="商品名称")
    add_parser.add_argument("--category", required=True,
                            choices=sorted(VALID_CATEGORIES),
                            help="商品类别")
    add_parser.add_argument("--stock", type=int, required=True, help="库存数量")
    add_parser.add_argument("--price", type=int, required=True, help="售价（整数分）")
    add_parser.add_argument("--cost", type=int, required=True, help="进货价（整数分）")

    sell_parser = subparsers.add_parser("sell", help="销售商品")
    sell_parser.add_argument("ITEM_NAME", help="商品名称")
    sell_parser.add_argument("--qty", type=int, required=True, help="销售数量")
    sell_parser.add_argument("--date", required=True, help="销售日期 (YYYY-MM-DD)")

    restock_parser = subparsers.add_parser("restock", help="补货")
    restock_parser.add_argument("ITEM_NAME", help="商品名称")
    restock_parser.add_argument("--qty", type=int, required=True, help="补货数量")
    restock_parser.add_argument("--date", required=True, help="补货日期 (YYYY-MM-DD)")

    low_stock_parser = subparsers.add_parser("low-stock", help="低库存商品列表")
    low_stock_parser.add_argument("--threshold", type=int, required=True, help="库存阈值")

    profit_parser = subparsers.add_parser("monthly-profit", help="月度利润统计")
    profit_parser.add_argument("--month", required=True, help="月份 (YYYY-MM)")

    args = parser.parse_args()

    try:
        if args.command == "add-item":
            add_item(args.name, args.category, args.stock, args.price, args.cost)
        elif args.command == "sell":
            sell(args.ITEM_NAME, args.qty, args.date)
        elif args.command == "restock":
            restock(args.ITEM_NAME, args.qty, args.date)
        elif args.command == "low-stock":
            low_stock(args.threshold)
        elif args.command == "monthly-profit":
            monthly_profit(args.month)
    except ValueError as e:
        print(f"错误：{e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
