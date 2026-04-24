# PROJETO: Otimizador de Corte de MDF
# OBJETIVO: Calcular a sobra de uma chapa após o corte de peças específicas

# 1. Medidas da Chapa Padrão (em milímetros)
comprimento_chapa = 2750
largura_chapa = 1830
area_total_chapa = comprimento_chapa * largura_chapa

# 2. Definição das Peças a serem cortadas (Exemplo: 4 Portas de Armário)
quantidade_pecas = 4
comp_peca = 600
larg_peca = 400

# 3. Cálculos de Área
area_uma_peca = comp_peca * larg_peca
area_total_cortada = area_uma_peca * quantidade_pecas

# 4. Resultado da Sobra
area_sobra = area_total_chapa - area_total_cortada
porcentagem_sobra = (area_sobra / area_total_chapa) * 100

# 5. Exibição dos Resultados (O que o usuário vê)
print("--- RELATÓRIO DE CORTE ---")
print(f"Área Total da Chapa: {area_total_chapa} mm²")
print(f"Área Utilizada: {area_total_cortada} mm²")
print(f"Área de Sobra: {area_sobra} mm²")
print(f"Aproveitamento: {100 - porcentagem_sobra:.2f}% da chapa.")
