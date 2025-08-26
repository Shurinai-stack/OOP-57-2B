from colorama import init, Fore, Back, Style

init(autoreset=True)

print(Fore.RED + "Ошибка: что-то пошло не так!")
print(Fore.GREEN + "Успех: всё прошло отлично!")
print(Back.YELLOW + Fore.BLACK + "Внимание!")
print(Style.BRIGHT + "Это яркий текст")
