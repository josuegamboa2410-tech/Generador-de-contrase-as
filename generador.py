print("hola mundo")
import random
characters = ("+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890")
contraseñas = int(input("que tan larga quieres la contraseña"))


contraseñagenerada = ""

for i in range(contraseñas):
    contraseñagenerada += random.choice(characters)

print("contraseña generada", contraseñagenerada)