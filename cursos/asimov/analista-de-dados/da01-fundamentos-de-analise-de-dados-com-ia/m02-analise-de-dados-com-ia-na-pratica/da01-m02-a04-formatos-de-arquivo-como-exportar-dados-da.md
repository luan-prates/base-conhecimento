---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de análise de dados com IA"
modulo: "Análise de Dados com IA na prática"
aula: 4
titulo: "Formatos de arquivo: como exportar dados da conversa com a IA"
duracao: "05:28"
status: transcrita
conteudo_id: 75604
video_id: "787e6ea5-8d19-4fae-9bf6-715f7fde7e70"
temas: []
---

# Formatos de arquivo: como exportar dados da conversa com a IA

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de análise de dados com IA](../da01-fundamentos-de-analise-de-dados-com-ia.md) › [Análise de Dados com IA na prática](da01-m02-analise-de-dados-com-ia-na-pratica.md)

← [Revisando os resultados e o código da IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a03-revisando-os-resultados-e-o-codigo-da-ia.md) · [Análise exploratória de dados com IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a05-analise-exploratoria-de-dados-com-ia.md) →

Material: <https://drive.google.com/drive/folders/1cn39FGOBQnSed0OshBeHrN6i_ro1xlrp?usp=drive_link>

## Transcrição

**[00:00]** Beleza, galera. Então, a gente conseguiu analisar os dados, conseguimos chegar no ponto ali onde a gente gerou os gráficos, onde a gente olhou o código Python que foi usado para análise, mas agora a gente quer tirar essas informações daqui e gerar um relatório, gerar alguma coisa. Como é que eu posso fazer isso? Bom, a forma mais fácil, obviamente, é pedindo para o chatpt, então consegue gerar um relatório completo com essas informações. Eu vou pedir para ele fazer isso em, pode ser em PDF. Vamos ver se ele vai conseguir fazer. Provavelmente, aqui também ele vai rodar um código Python por debaixo dos panos que vai estruturar isso num relatório. Vamos ver depois o que ele vai derrubar para a gente. Então, aqui ele gerou o relatório. Vamos ver o que ele fez para a gente. Olha aí, então ele botou aqui as informações, objetivo, top 5 estados por receita.

**[00:45]** Até botou uma descrição aqui do sanity check que ele fez. Então, o que ele verificou, olha assim para garantir que os dados estão fazendo sentido. E no final, colou aqui o gráfico, evolução trimestral da receita e gerou ainda uma conclusão aqui no final. Comportamento observado compatível com o perfil histórico da base e distribuição do comércio eletrônico brasileiro. Beleza. Mas um arquivo PDF como esse é uma das formas que vocês têm de extrair os dados e de estruturar as saídas de um modelo de A. E aqui eu quero falar um pouquinho sobre as outras formas que vocês têm disponíveis. Então, vejam essa tabela comparativa aqui. Então, galera, o PDF é um arquivo binário, na verdade. Vocês estão vendo que tem essa linha do binário estruturado. Esses arquivos aqui são mais customizáveis, eles incluem, por exemplo, aqui Excel para tabelas e planilhas, ou um texto estruturado, no caso de um relatório em .docx, arquivo Word.

**[01:31]** E esses arquivos aqui são bons para quem está acostumado a trabalhar em empresas, provavelmente já estão lidando com esse tipo de arquivo todos os dias. Só que ele tem um problema, é muito difícil para os modelos de A extrair o texto que tem dentro desses arquivos. Em alguns casos, pode até ser impossível, como é o caso do PDF. Por isso, se vocês estiverem analisando dados com o IA, muitas vezes vai ser mais interessante trabalhar com arquivos de texto bruto, texto bruto significa que são arquivos que vocês podem abrir em um editor de texto qualquer, bloco de notas e a informação vai estar lá. Isso é uma coisa que vocês não conseguem fazer com arquivo Excel, ou um arquivo PDF, por exemplo. Então, o equivalente de uma planilha Excel para um formato de texto bruto é um arquivo CSV, que é justamente o formato do arquivo que a gente utilizou para fazer toda essa análise aqui, o arquivo de pedidos.olist. O formato de texto de um relatório PDF seria um relatório em HTML, eu vou até pedir para o chat.pt fazer isso para a gente poder comparar, vou pedir para ele, pode gerar um relatório HTML?

**[02:26]** Então, ele gerou que o relatório eu poderia baixar, mas aqui embaixo ele até botou uma exibição de como esse relatório fica, posso abrir aqui em tela cheia, vejam que aparece aqui um relatório certinho, top 5 status por receita, nesse caso ele não colou o gráfico, infelizmente, mas tudo bem. Mas vejam que interessante, dá para ver também o código aqui, o que é esse código? Esse código é a exibição do arquivo HTML em formato texto, e isso é algo que as IAs conseguem consumir. Então, se ela vê um relatório aqui que é em HTML, ela consegue ler toda a informação que tem dentro daquele relatório, diferente de um arquivo PDF, que muitas vezes a informação vai estar inacessível para as IAs. E por fim, a versão de texto bruto de um texto mais estruturado, como um arquivo .docx, por exemplo, é um arquivo que é chamado markdown ou .md. Se vocês já estão trabalhando com IA há algum tempo, provavelmente já viram vários desses arquivos .md por aí, e significam markdown.

**[03:14]** Essencialmente, uma forma de usar texto bruto, só texto mesmo, para incluir um pouquinho de formatação, como por exemplo, itálico, negrito, esse tipo de coisa. E aqui eu tenho até uma pastinha com exemplos de arquivos, só para reforçar para vocês, que esses arquivos aqui, .md, que é o markdown, .html, que é um arquivo HTML em relatório, e o arquivo .csv, são arquivos de texto, sim. Então, aqui eu tenho um arquivo de anotações, se eu abri ele, vocês vão ver que ele é simplesmente um arquivo de texto bruto. Está aqui um texto formatado com hashtag, e depois tem aqui uma coisa em negrito, aqui dois hashtags para simbolizar outro título, e eu estou aqui abrindo com um editor de texto padrão, poderia ser o bloco de notas do Windows, qualquer outro editor de texto, vai abrir dessa mesma forma. Da mesma forma, esse arquivo de relatório, eu poderia abrir aqui com um editor de texto também, vocês vão ver que ele é simplesmente um arquivo de texto.

**[04:00]** E um outro .csv de vendas aqui, que representa uma tabela como aquela lá do Google Sheets, eu também consigo abrir como um arquivo de texto. Então, aqui está a tabela no .csv, em um arquivo .csv, cada uma das colunas é separada por vírgula. Então, essa vírgula aqui, que agora até está colorida em todas as partes, delimita cada uma das colunas. Então, aqui é o cabeçalho da primeira coluna, é a primeira linha, a segunda linha, assim por diante, aí vem a próxima coluna, e assim por diante. E de novo, se estiverem trabalhando com IAs, IAs lidam muito bem com texto, elas também conseguem gerar texto de uma forma muito fácil. Então, vocês vão sempre preferir trabalhar com arquivos em texto bruto, então .csv, HTML, Markdown, tanto para as IAs consumirem isso, quanto para depois elas gerarem os arquivos. Claro, nada impede as IAs também de conseguirem processar arquivos Excel, PDF, e se vocês testarem, vocês vão também conseguir fazer isso.

**[04:46]** Só que a partir de um certo nível na análise de dados, tanto por questão de consumo de tokens, quanto por questão da IA alucinar menos, vocês vão ver que muitas vezes trabalhando com arquivos de texto bruto, vocês vão conseguir lidar melhor do que se for arquivos mais estruturados, complexos para IA. E eu sei que cada vez mais as IAs estão conseguindo trabalhar com arquivos diferentes, com formatos diferentes, mas na minha experiência acaba sendo muito mais prático e dá resultados muito melhores no momento que a gente trabalha com arquivos de texto usando as IAs. Mas beleza, galera. Até aqui a gente estava fazendo uma análise de dados direcionada, eu já sabia o que eu queria encontrar, mas agora eu quero começar de novo do zero a análise e mostrar para vocês como é que seria o passo a passo de uma análise de dados exploratória quando a gente não sabe exatamente o que a gente quer encontrar ali dentro dos dados. Então, vamos para a próxima aula.

---

← [Revisando os resultados e o código da IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a03-revisando-os-resultados-e-o-codigo-da-ia.md) · [Análise exploratória de dados com IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a05-analise-exploratoria-de-dados-com-ia.md) →
