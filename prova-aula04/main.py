import time

print("\n--------------- CÁLCULO DE MÉDIA ARITMÉTICA ---------------")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

def media(nota1, nota2, nota3):
     return (nota1 + nota2 + nota3) / 3

media_aritmetica = media(nota1,nota2,nota3)
print("\nCalculando sua média...")
time.sleep(3)
print(f"Suas notas são: {nota1}, {nota2} e {nota3}, portanto sua média é: {media_aritmetica:.2f}\n") 
