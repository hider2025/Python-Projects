def main():
    sub = Date_of_birth()
    if sub is not None:
        print(sub)


def Date_of_birth():
    while True:
        try:
            year = int(input("سال تولد خود را وارد کنید و برای خروج عدد 0 را وارد کنید: "))

            if year == 0:
                print("ممنون از استفاده از کد")
                return

            if not 1300 <= year <= 1405:
                print("عدد بین 1300 تا 1405 انتخاب کنید")
                continue

            month = int(input("عدد ماه تولد را وارد کنید: "))

            if not 1 <= month <= 12:
                print("لطفا بین اعداد 1 تا 12 انتخاب کنید")
                continue

            while True:
                dey = int(input("روز تولد خود را وارد کنید: "))

                if 1 <= month <= 6:
                    if 1 <= dey <= 31:
                        break
                    else:
                        print("حداکثر 31 است")

                elif 7 <= month <= 11:
                    if 1 <= dey <= 30:
                        break
                    else:
                        print("حداکثر 30 است")

                elif month == 12:
                    if 1 <= dey <= 29:
                        break
                    else:
                        print("حداکثر 29 است")

            x = (((year * 12) + month) * 30) + dey
            y = (((1405 * 12) + 9) * 30) + 9

            c = y - x

            months, days = divmod(c, 30)
            years, months = divmod(months, 12)

            Total = [
                f"سال {years}",
                f"ماه {months}",
                f"روز {days}"
            ]

            return Total

        except ValueError:
            print("لطفا فقط عدد وارد کنید")


main()
