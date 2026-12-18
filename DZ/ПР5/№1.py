TAX_RATE = 0.13


def format_currency(amount: float) -> str:
    """Форматирует денежную сумму до 2 знаков с пробелами в качестве разделителей тысяч."""
    return f"{amount:,.2f}".replace(",", " ")


def main():
    """Запрашивает годовой доход, рассчитывает налог и выводит финансовый отчет."""
    gross_income = float(input("Введите ваш годовой доход (в рублях): "))
    
    tax_amount = gross_income * TAX_RATE
    net_income = gross_income - tax_amount
    
    print("\n--- Результаты расчета ---")
    print(f"Общая сумма дохода: {format_currency(gross_income)} руб.")
    print(f"Сумма рассчитанного налога (13%): {format_currency(tax_amount)} руб.")
    print(f"Сумма «на руки» после вычета налога: {format_currency(net_income)} руб.")


if __name__ == "__main__":
    main()
