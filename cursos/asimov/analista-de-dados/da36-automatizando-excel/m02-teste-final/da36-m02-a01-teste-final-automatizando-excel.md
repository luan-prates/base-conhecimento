---
tipo: material
curso: "Analista de Dados"
disciplina: "Automatizando Excel"
modulo: "Teste Final"
aula: 1
titulo: "Teste Final – Automatizando Excel"
duracao: ""
status: material
conteudo_id: 72458
video_id: ""
temas: []
---

# Teste Final – Automatizando Excel

[Analista de Dados](../../00-analista-de-dados.md) › [Automatizando Excel](../da36-automatizando-excel.md) › [Teste Final](da36-m02-teste-final.md)

← [Quiz 1 – Automatizando Excel](../m01-curso-completo/da36-m01-a07-quiz-1-automatizando-excel.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Para que as alterações feitas em um Workbook na memória do Python sejam aplicadas ao arquivo físico no disco, qual método deve ser invocado?**

- save()
- commit()
- update()
- close()

**2. Ao inserir fórmulas em células utilizando o ‘openpyxl’, como por exemplo sheet["A3"] = "=SUM(A1:A2)", qual regra fundamental deve ser seguida para garantir a compatibilidade?**

- As fórmulas devem ser escritas em português, acompanhando o idioma do sistema operacional.
- Não se pode usar strings; as fórmulas devem ser objetos da classe ‘Formula’.
- As fórmulas devem estar sempre em inglês e utilizar vírgulas como separadores de argumentos.
- É obrigatório o uso de letras minúsculas para os nomes das funções (ex: ‘=sum()’).

**3. Qual o comando correto para selecionar a aba ativa de um Workbook recém-criado com wb = Workbook()?**

- sheet = wb.active
- sheet = wb.select_sheet()
- sheet = wb.get_active_sheet()
- sheet = wb["Active"]

**4. Ao automatizar processos no Excel, qual é a principal diferença conceitual entre o uso da biblioteca ‘pandas’ e da biblioteca ‘openpyxl’?**

- O ‘pandas’ é utilizado exclusivamente para arquivos ‘.xls’ antigos, enquanto o ‘openpyxl’ suporta apenas o formato ‘.csv’.
- O ‘openpyxl’ só consegue ler arquivos, enquanto o ‘pandas’ é a única biblioteca capaz de criar novos arquivos ‘.xlsx’.
- O ‘pandas’ é focado na manipulação de dados, enquanto o ‘openpyxl’ oferece acesso completo à estrutura e estilo das planilhas.
- Não há diferença técnica, pois o ‘openpyxl’ é apenas uma versão mais antiga e obsoleta do ‘pandas’.

**5. Qual atributo do objeto Workbook deve ser utilizado para obter uma lista com os nomes de todas as abas presentes no arquivo?**

- all_pages
- list_sheets
- sheetnames
- get_sheet_names()

**6. Ao configurar o alinhamento de uma célula, qual parâmetro da classe Alignment permite fazer com que o texto seja quebrado automaticamente em múltiplas linhas?**

- wrapText=True
- shrink_to_fit=True
- multi_line=True
- auto_break=True

**7. No contexto da criação de gráficos, por que é recomendável utilizar o ‘deepcopy’ do módulo ‘copy’ ao gerar variações de um gráfico existente?**

- Porque o ‘openpyxl’ não suporta a criação de mais de um gráfico por planilha sem clonagem.
- Para reduzir o tamanho final do arquivo ‘.xlsx’ comprimindo os dados do gráfico.
- Para evitar que alterações no novo gráfico afetem o gráfico original, pois ambos apontariam para o mesmo objeto na memória.
- Para traduzir automaticamente os títulos do gráfico para outros idiomas.

**8. Para iterar sobre todas as linhas preenchidas de uma coluna específica em uma aba chamada ‘sheet’, qual atributo deve ser usado para definir o limite final do loop ‘range’?**

- sheet.length
- sheet.full_rows
- sheet.max_row
- sheet.last_cell

**9. Qual a utilidade da classe Translator dentro do módulo openpyxl.formula.translate?**

- Converter valores numéricos em extensos para relatórios financeiros.
- Ajustar as referências de uma fórmula ao movê-la de uma célula para outra.
- Traduzir o conteúdo de texto das células entre diferentes idiomas usando APIs externas.
- Traduzir o nome das funções do Português para o Inglês automaticamente.

**10. Qual é o comportamento do método merge_cells("A1:D1")?**

- Cria uma borda espessa ao redor do intervalo especificado.
- Copia o conteúdo de A1 para todas as outras células do intervalo (B1,C1,D1).
- Une as células de A1 até D1 em uma única célula gigante, mantendo apenas o valor da célula superior esquerda.
- Soma os valores das células de A1 até D1 e coloca o resultado em A1.

**11. Como deve ser inserida uma fórmula de soma para o intervalo A1 até A2 em uma célula utilizando openpyxl?**

- sheet["A3"] = "=SOMA(A1:A2)"
- sheet["A3"] = "=SUM(A1:A2)"
- sheet["A3"] = SUM(A1, A2)
- sheet["A3"].formula = "SUM(A1:A2)"

**12. Qual é a função do parâmetro titles_from_data=True ao adicionar dados a um gráfico com add_data()?**

- Traduz os títulos dos dados para o idioma configurado no sistema operacional.
- Faz com que o título principal do gráfico seja copiado da célula A1.
- Indica que a primeira linha da seleção de dados contém os nomes das séries.
- Gera automaticamente títulos para os eixos X e Y.

**13. No contexto de gráficos de barras, o que acontece se você definir chart.type = "bar" em vez de "col"?**

- O gráfico passa de colunas verticais para barras horizontais.
- O gráfico de barras é convertido automaticamente em um gráfico de linhas.
- As barras do gráfico ficam empilhadas uma sobre a outra.
- O gráfico muda de barras sólidas para barras com preenchimento degradê.

**14. Qual atributo de uma planilha (sheet) permite descobrir o número da última linha preenchida para automatizar iterações?**

- length
- max_row
- last_row
- row_count

---

← [Quiz 1 – Automatizando Excel](../m01-curso-completo/da36-m01-a07-quiz-1-automatizando-excel.md)
