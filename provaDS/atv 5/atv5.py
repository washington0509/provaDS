valor_produto = float(input("qual o valor do produto? "))
desconto_produto = float(input("qual o desconto do produto? por favor escreva 0 e ponto  antes do numero "))

desconto = valor_produto * desconto_produto
valor_total = valor_produto - desconto

print(f"o valor do desconto é {desconto:.0f}")
print(f"o valor do total é {valor_total:.0f}")
