from datetime import datetime, timedelta
import locale

locale.setlocale(locale.LC_ALL, 'es_ES.UTF-8')

print(datetime.now())
format_date = (datetime.now() + timedelta(days=7)).strftime("%d-%m-%y %H:%M:%S")
print(format_date)
yesterday = (datetime.now() - timedelta(days=1)).strftime("%A-%B-%Y %H:%M:%S")
print(yesterday)
now = datetime.now()
cumple = datetime(year=1983, month=12, day=31)
dias_pasados = (now - cumple).days
print(f"Días pasados desde mi cumpleaños: {dias_pasados}")
# Cálculo de edad
edad = now.year - cumple.year - ((now.month, now.day) < (cumple.month, cumple.day))
print(f"Edad: {edad}")

