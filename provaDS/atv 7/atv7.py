nota_final = float(input("Qual a nota final (0/10)" ))

if nota_final >= 7:
    print("aprovado")
elif nota_final >= 5 and nota_final < 7:
    print("Recuperacao")
else:
    print("Reprovado")
