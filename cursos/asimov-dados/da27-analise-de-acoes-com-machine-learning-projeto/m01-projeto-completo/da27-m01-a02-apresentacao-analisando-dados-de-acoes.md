---
tipo: aula
curso: "Analista de Dados"
disciplina: "Análise de ações com Machine Learning (projeto)"
modulo: "Projeto completo"
aula: 2
titulo: "Apresentação – Analisando dados de ações"
duracao: "02:00"
status: transcrita
conteudo_id: 1703
video_id: "fec7f8d0-6e2b-445d-9691-b2257473948a"
temas: []
---

# Apresentação – Analisando dados de ações

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de ações com Machine Learning (projeto)](../da27-analise-de-acoes-com-machine-learning-projeto.md) › [Projeto completo](da27-m01-projeto-completo.md)

← [Apresentação do módulo](../m01-projeto-completo/da27-m01-a01-apresentacao-do-modulo.md) · [Biblioteca YFinance](../m01-projeto-completo/da27-m01-a03-biblioteca-yfinance.md) →

Material: <https://drive.google.com/file/d/11347UXG7H1seVz3jStz2TrZOMYeRx18K/view?usp=sharing>

## Transcrição

**[00:00]** Então, sejam bem-vindos ao primeiro projeto dessa sessão, Aplicando Data Science para o Mercado Financeiro. Aqui a gente vai usar tudo o que a gente já estudou anteriormente, Python, pandas, visualização de dados, para trabalhar com dados do mercado financeiro, especificamente o mercado acionário, que acho que é o mais popular e a porta de entrada para quem começa nesse mundo. Mas mesmo que vocês nunca tenham investido ou tenham pouquíssimo contato com isso, eu vou tentar ressaltar alguns conceitos para que vocês entendam a ideia da coisa, e se vocês já têm alguma experiência, são, de repente, entusiastas da área, ou mesmo trabalham com isso, eu acho que eu vou dar aqui dicas fundamentais de técnicas que eu uso do Python, do pandas, para poder manipular os dados e até mesmo desenvolver aquilo que eu falava que era o mais importante da programação, que é o pensamento analítico, é saber que tipo de coisas a gente tem que cuidar quando está trabalhando com esse tipo de dado, ou mesmo que cuidados eu tenho que ter para fazer as perguntas certas para os meus dados.

**[00:54]** Então, aqui nesse projeto, a gente vai replicar todo esse Jupyter que eu coloquei aqui, vocês vão ganhar uma cópia dele para poder trabalhar aí no computador de vocês, eu vou fazendo com calma, e eu vou utilizar uma biblioteca chamada Yahoo Finance, que é uma biblioteca muito poderosa que consome dados da API do Yahoo. Então, vai nos facilitar muito aqui para poder conseguir dados de abertura, máximo, mínimo e fechamento de cada ação ao longo do tempo. A gente conseguiria fazer alguns plots, puxar uma série de informações delas, como dividendos, splits, informações, até alguns dados financeiros das empresas, tudo dentro do Python, e a gente vai pegar e vai responder uma série de perguntas sobre o comportamento de ações no mercado financeiro. E aí, no fim, eu ainda queria que vocês testem uma estratégia de investimento muito discutida, que é, vale a pena montar uma carteira de investimentos que compre as ações que mais pagaram dividendos nos últimos anos?

**[01:49]** Então, se vocês boiaram no que eu falei, fiquem tranquilos, eu vou explicar cada um dos conceitos e eu quero que vocês saiam daqui tirando o máximo do que eu puder compartilhar da minha experiência. Vamos lá.

---

← [Apresentação do módulo](../m01-projeto-completo/da27-m01-a01-apresentacao-do-modulo.md) · [Biblioteca YFinance](../m01-projeto-completo/da27-m01-a03-biblioteca-yfinance.md) →
