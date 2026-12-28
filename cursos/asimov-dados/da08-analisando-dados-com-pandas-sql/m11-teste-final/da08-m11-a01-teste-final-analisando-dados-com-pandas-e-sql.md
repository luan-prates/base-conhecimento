---
tipo: material
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Teste Final"
aula: 1
titulo: "Teste Final – Analisando Dados com Pandas e SQL"
duracao: ""
status: material
conteudo_id: 72460
video_id: ""
temas: []
---

# Teste Final – Analisando Dados com Pandas e SQL

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Teste Final](da08-m11-teste-final.md)

← [Desafio Final](../m10-desafio-final/da08-m10-a01-desafio-final.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Ao utilizar df.sort_values(by='Coluna_A'), qual o comportamento padrão de ordenação?**

- Ordenação descendente (do maior para o menor).
- Ordenação ascendente (do menor para o maior).
- Ordenação aleatória para fins de amostragem.
- Ordenação baseada no tamanho da string da célula.

**2. Como o Pandas lida com uma condição composta onde queremos filtrar dados que atendam a dois critérios simultaneamente?**

- Utilizando uma vírgula entre as expressões dentro dos colchetes.
- Utilizando o símbolo & e colocando cada condição entre parênteses.
- Utilizando a palavra-chave and entre as condições.
- Utilizando o símbolo | para garantir que ambos sejam verdadeiros.

**3. Se você deseja realizar uma alteração permanente em um DataFrame sem precisar atribuí-lo a uma nova variável, qual parâmetro deve ser utilizado?**

- permanent=True
- copy=False
- overwrite=True
- inplace=True

**4. Qual a diferença entre os métodos unique() e nunique()?**

- nunique() é mais rápido que unique() para tabelas pequenas.
- unique() retorna os valores distintos e nunique() retorna a quantidade desses valores.
- unique() limpa o DataFrame e nunique() apenas conta os erros.
- Ambos retornam a mesma lista de valores, mas em formatos diferentes.

**5. O método df.info() é extremamente útil no início de uma análise porque:**

- Ele fornece um resumo dos tipos de dados, valores nulos e uso de memória.
- Ele calcula automaticamente a média e o desvio padrão de todas as colunas.
- Ele exibe as primeiras cinco linhas do conjunto de dados.
- Ele traduz os nomes das colunas para o idioma local.

**6. Qual método permite reorganizar os dados de um DataFrame criando uma tabela dinâmica, similar ao Excel?**

- dynamic_table()
- pivot_table()
- reshape_df()
- group_data()

**7. I. O Pandas utiliza o NumPy como base para suas operações, o que permite que cálculos em Series e DataFrames sejam vetorizados, evitando loops explícitos em Python e aumentando a performance. II. Diferente de uma lista nativa do Python, uma Series do Pandas é projetada para conter dados de um único tipo (homogêneos), possuindo um índice associado que permite o alinhamento automático de dados em operações aritméticas III. Ao realizar um merge entre dois DataFrames, o Pandas exige obrigatoriamente que as colunas de ligação tenham o mesmo nome em ambas as tabelas, caso contrário, a função retornará um erro de compilação.**

- F, F, F.
- F, V, V.
- V, V, F.
- V, V, V.

**8. Ao trabalhar com Series Temporais no Pandas, qual é a função do método pd.date_range().**

- Sua única função é ordenar o DataFrame de forma decrescente.
- O método gera uma sequência de datas (como um DatetimeIndex) dentro de um período definido.
- Ele serve para preencher valores nulos (NaN) em colunas de texto.
- Ele é utilizado exclusivamente para converter arquivos Excel em formatos de data.

**9. Ao realizar a soma de duas Series no Pandas que possuem índices diferentes, o que acontece com os índices que não são comuns a ambas?**

- Eles recebem o valor de zero para permitir a soma.
- Ocorre um erro de execução (ValueError).
- Eles são ignorados e removidos do resultado final.
- Eles são preenchidos com o valor NaN (Not a Number).

**10. O que a função pd.read_html() retorna ao ser executada com sucesso?**

- Uma lista de objetos DataFrame, um para cada tabela encontrada na página.
- Um arquivo PDF com os dados formatados.
- Um erro, pois o Pandas não lê dados da internet diretamente.
- Uma única string contendo todo o código da página.

**11. Para que serve o método value_counts() em uma Series do Pandas?**

- Para contar quantas vezes cada valor único aparece na coluna.
- Para calcular a média ponderada dos valores.
- Para somar todos os valores numéricos da série.
- Para verificar se há valores nulos na série.

**12. Qual a utilidade do método memory_usage()?**

- Verificar o espaço disponível no disco rígido (HD).
- Informar quantos bytes cada coluna do DataFrame está consumindo.
- Aumentar a velocidade de processamento do computador.
- Liberar espaço na memória RAM deletando o DataFrame.

**13. Ao utilizar métodos de manipulação de estrutura no Pandas, como dropna(), reset_index() ou drop(), qual é o comportamento padrão da biblioteca em relação ao DataFrame original?**

- O método realiza a operação em uma cópia e nos devolve essa cópia com as alterações, mantendo a estrutura original intacta, a menos que o parâmetro inplace=True seja utilizado.
- As alterações são aplicadas automaticamente ao DataFrame original para otimizar o uso de memória.
- O Pandas retorna um erro caso o usuário não especifique se deseja salvar as alterações em uma nova variável.
- O DataFrame original é deletado e substituído por uma Series temporária contendo apenas os dados processados.

**14. Como se comporta o método join() por padrão em comparação ao merge()?**

- O merge() é muito mais lento que o join() para qualquer operação.
- O join() combina DataFrames baseando-se em seus índices, enquanto o merge() usa colunas.
- O join() é exclusivo para arquivos Excel.
- Não há diferença, são sinônimos perfeitos.

**15. O que acontece se você tentar criar uma Series passando um dicionário como dado?**

- O Pandas utiliza as chaves do dicionário como índices da Series.
- Ocorre um erro, pois o Pandas só aceita listas.
- O dicionário é convertido em um DataFrame de uma única linha.
- As chaves são ignoradas e apenas os valores são armazenados.

---

← [Desafio Final](../m10-desafio-final/da08-m10-a01-desafio-final.md)
