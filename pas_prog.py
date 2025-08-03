import random 
pas_long = int(input('Выберите длину пароля: '))
chars = "=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
pas = ""
for i in range(pas_long):
    pas += random.choice(chars)
print('Ваш пароль:' ,pas)