USD_TO_RUB = 95.50


def convert_usd_to_rub(amount_usd: float) -> float:
    """Конвертирует указанную сумму из долларов США в российские рубли по заданному курсу."""
    return amount_usd * USD_TO_RUB


def main():
    """Запрашивает сумму в долларах и выводит результат конвертации в рублях."""
    usd_amount = float(input("Введите сумму в долларах США ($): "))
    rub_amount = convert_usd_to_rub(usd_amount)
    
    formatted_rub = f"{rub_amount:,.2f}".replace(",", " ")
    print(f"{usd_amount:.2f} USD по курсу {USD_TO_RUB} составляет {formatted_rub} руб.")


if __name__ == "__main__":
    main()
