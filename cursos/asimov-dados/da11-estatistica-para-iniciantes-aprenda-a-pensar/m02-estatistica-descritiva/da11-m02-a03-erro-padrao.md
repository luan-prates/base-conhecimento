---
tipo: material
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Estatística descritiva"
aula: 3
titulo: "Erro-padrão"
duracao: ""
status: material
conteudo_id: 71478
video_id: ""
temas: []
---

# Erro-padrão

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Estatística descritiva](da11-m02-estatistica-descritiva.md)

← [Medidas de dispersão](../m02-estatistica-descritiva/da11-m02-a02-medidas-de-dispersao.md) · [Coeficiente de Variação](../m02-estatistica-descritiva/da11-m02-a04-coeficiente-de-variacao.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Conteúdo

Além do desvio padrão, temos outra medida chamada de erro-padrão. O erro-padrão (EP) nos mostra o quão bem a média de uma amostra representa a média da população da qual ela foi retirada. Ou seja, se ela estima precisamente a média populacional.

Então, quanto menor for o erro-padrão, mais precisamente a média da amostra representará a média da população. Ele pode ser calculado da seguinte forma:

```
EP = σ/√n
```

Onde σ é o desvio-padrão (DP) populacional, e N é o número e observações. No entanto, como raramente temos acesso ao DP populacional, usamos uma estimativa do EP calculada a partir do DP amostral (s). O resultado vai estar na mesma unidade de medida utilizada na amostra.

Amostras menores apresentam um erro padrão maior, visto que estimam com menor precisão a média populacional e apresentam maior variabilidade ao longo de amostragens sucessivas. Por exemplo: um conjunto de amostras de 10 observações/indivíduos cada extraídas de um mesmo banco de dados teriam maior variabilidade entre – e por consequência maior EP – do que um conjunto de amostras de 100 observações.

Em suma: um erro-padrão **maior** indica que temos maior incerteza sobre o dado real do parâmetro de interesse, enquanto um erro-padrão **menor** indica menor incerteza e, logo, maior confiança de que a estatística calculada está mais precisa.

Em Python, o erro-padrão pode ser calculado facilmente usando a biblioteca Scipy através da função `sem`

```
import numpy as np
from scipy.stats import sem

# Dados de exemplo
dados = [10, 12, 11, 9, 10, 15, 13, 11]
erro_padrao = sem(dados)
print(f"Erro Padrão: {erro_padrao}")
```

A leitura desse valor seria algo como “Se eu coletasse várias amostras de n indivíduos sucessivamente, a média dessas amostras tenderia a variar em torno de (valor do erro padrão) ao redor da média real da população”.

---

← [Medidas de dispersão](../m02-estatistica-descritiva/da11-m02-a02-medidas-de-dispersao.md) · [Coeficiente de Variação](../m02-estatistica-descritiva/da11-m02-a04-coeficiente-de-variacao.md) →
