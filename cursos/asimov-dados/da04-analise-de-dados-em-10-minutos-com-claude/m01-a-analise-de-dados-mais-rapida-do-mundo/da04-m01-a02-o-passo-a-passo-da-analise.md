---
tipo: aula
curso: "Analista de Dados"
disciplina: "Análise de dados em 10 minutos com Claude Code"
modulo: "A análise de dados mais rápida do mundo"
aula: 2
titulo: "O passo a passo da análise"
duracao: "05:02"
status: transcrita
conteudo_id: 75926
video_id: "ef2e2eee-5bf1-4d71-b028-b7e0b015cdf6"
temas: []
---

# O passo a passo da análise

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de dados em 10 minutos com Claude Code](../da04-analise-de-dados-em-10-minutos-com-claude.md) › [A análise de dados mais rápida do mundo](da04-m01-a-analise-de-dados-mais-rapida-do-mundo.md)

← [Analisando dados em 10 minutos](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a01-analisando-dados-em-10-minutos.md) · [Como um sênior analisa dados?](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a03-como-um-senior-analisa-dados.md) →

Material: <https://drive.google.com/file/d/1YAxiCA97EGnPjOj1Snh2x2CmtZBDex7a/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, galera. Agora, deixa eu explicar um pouquinho do que aconteceu exatamente na última aula. Porque o Claude estava escrevendo o texto, eu estava explicando para vocês, ficou uma coisa meio que atrás da outra, mas agora eu vou com um pouquinho mais de calma explicar exatamente o que aconteceu aqui. Em primeiro lugar, vocês devem ter percebido que isso era uma análise exploratória de dados. E nesse tipo de análise, a gente começa carregando os dados. Então, aqui assim, nessa parte inicial, o Claude fez exatamente isso, carregando os dados. Depois, conferiu os dados para ver se tinham valores nulos, se tinha algum problema com os dados. Ele percebeu que as datas estavam como texto, então ele usou esse toDateTime aqui para traduzir isso para um valor que representa datas de fato. Criou colunas de faturamento, mês, semana, investigou qual o número de produtos, regiões e canais que existiam. E aí, começou a responder as perguntas que eu fiz lá no começo, no meu prompt inicial.

**[00:49]** Produz campeões de faturamento, plotou um gráfico, explicou umas conclusões. Avaliou o faturamento de cada produto mês a mês, plotou um gráfico, botou as conclusões. Fez uma outra pergunta aqui do faturamento semana a semana, que foi outra coisa que eu comentei, plotou um gráfico, botou as conclusões. Vejam que ele está seguindo exatamente o passo a passo que seria uma análise exploratória de dados de verdade, que um analista humano faria também. Que é basicamente carregar os dados, ajustar algumas coisas e começar a se fazer perguntas, talvez plotar um gráfico, tirar alguma conclusão, e assim em diante, você vai avaliando cada vez mais. E aqui ele terminou a conversa, se a gente descer aqui até a parte de baixo, eu posso escrever mais coisas aqui, se eu quisesse mandar mais um comando para ele, por enquanto eu não quero. Mas vejam que de fato é uma análise exploratória de dados, diferente de simplesmente usar IA pela interface, ou até mesmo usar uma IA pelo terminal aqui, como o caso do Cloud Code, mas pedir para ele fazer uma análise, ele retorna um blocão, um script completo, ou até mesmo pode criar um notebook, mas muitas vezes eles acabam botando tudo dentro de um bloco de código.

**[01:47]** Aqui está estruturado como um analista de dados realmente pensaria e faria cada um desses passos. Bom, e o que precisa para rodar esse setup de análise de dados? Eu estou usando aqui basicamente o Cloud Code e o UV, que é um gerenciador de Python e de dependências de Python, então pandas, matplotlib, esses programas que Python usa para fazer análise de dados. Mas calma que mais para frente eu vou me aprofundar e explicar exatamente como a gente instala. E isso tudo, galera, funciona porque aqui na pasta, onde eu tenho o arquivo de vendas, na verdade está dentro de um projeto maior que já está estruturado com arquivos, de forma que o Cloud consiga pegar e entender que ele precisa fazer uma análise de dados na forma que eu mostrei aqui para vocês. Então, estando dentro dessa estrutura que vocês podem baixar aqui nos materiais do curso, o Cloud vai partir de um prompt inicial que eu passei no começo, vai verificar se o UV está instalado, a partir disso ele vai fazer uma instalação de Python nessa pasta do projeto aqui, onde ele vai também instalar o Jupyter, ele vai então subir o ambiente, como ele falou aqui, instalou as dependências e criou esse servidor de Jupyter.

**[02:49]** Para quem não conhece, essencialmente significa que ele vai criar o ambiente onde está rodando esse notebook aqui interativo com código, gráficos e texto. E como eu mostrei para vocês antes, ele bota um link aqui de acesso também. No momento que eu fechar a conversa com o Cloud, ele vai desligar esse ambiente aqui, eu não vou mais ter acesso aqui no navegador, mas aí é só voltar nessa conversa que ele liga de novo. Ele usou um MCP do Jupyter, então um conector do Cloud Code com o Jupyter diretamente para ele conseguir manipular as coisas aqui dentro do Jupyter, avaliou o conteúdo que tinha na pasta de dados, então foi explorar se tinha tabelas, se tinha alguma informação lá dentro, avaliou aqui, entendeu que tipo de dados que estavam lá dentro, fez aquelas perguntas de esclarecimento, começou a análise, para fazer isso ele teve que carregar algumas skills, algumas habilidades, uma de analista sênior, uma de verificação de leitura de dados, depois teve outra skill aqui de revisão crítica e uma outra skill de criação de gráficos, e com essas skills, com essas habilidades carregadas e o MCP do Jupyter, ele consegue conectar e interagir diretamente, criando todos os gráficos, criando todas as análises, inclusive revisando as próprias análises que ele está fazendo para garantir que não está passando nenhum erro.

**[03:57]** Então, passando bem por cima, é assim que funciona essa análise exploratória de dados aqui com o Cloud Code, e como eu sei que vocês vão se interessar por isso, eu posso usar um comando aqui, barra usage, para ver o quanto que ele gastou, o quanto que consumiu de créditos, e o custo total da sessão atual que eu estou foi de 3 dólares e 71 centavos, tá gente? Na verdade, esse daqui seria o custo se eu estivesse pagando pelo uso da API dele, mas como eu tenho a conta PRO do Cloud, ele está, na verdade, consumido da minha sessão, então, consumiu, na verdade, 15% da minha sessão. Tudo isso, basicamente, para dizer para vocês que o custo é bem baixo, e no restante do curso, eu quero explicar para vocês o que tem nesses arquivos aqui, nessa estrutura do projeto que faz isso funcionar. Então, a gente vai passando arquivo por arquivo, vou explicando para vocês qual a utilidade deles e onde vocês podem mexer para configurar um pouco o comportamento do Cloud, e lá no final, eu vou mostrar mais alguns exemplos práticos disso acontecendo em tempo real.

**[04:50]** Mas antes de passar para essa parte, eu quero explicar para vocês por que uma análise de dados efetiva tem que ser feita dessa forma aqui, passando passo a passo, fazendo uma pergunta de cada vez. Então, bora lá para a próxima aula.

---

← [Analisando dados em 10 minutos](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a01-analisando-dados-em-10-minutos.md) · [Como um sênior analisa dados?](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a03-como-um-senior-analisa-dados.md) →
