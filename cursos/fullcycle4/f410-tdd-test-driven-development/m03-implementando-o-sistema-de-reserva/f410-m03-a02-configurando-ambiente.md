---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 2
titulo: "Configurando ambiente"
duracao: "04:38"
status: transcrita
conteudo_id: 14886
video_id: "a2e8f6b8-56c9-47a1-8b8c-76872721ea7a"
temas: []
---

# Configurando ambiente

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Entendendo o projeto prático](../m03-implementando-o-sistema-de-reserva/f410-m03-a01-entendendo-o-projeto-pratico.md) · [Iniciando pelo range de datas](../m03-implementando-o-sistema-de-reserva/f410-m03-a03-iniciando-pelo-range-de-datas.md) →

## Transcrição

**[00:00]** Bom pessoal, então chegou a hora de a gente colocar a mão na massa e começar a setar o nosso ambiente para a gente trabalhar. Primeira coisa aqui que eu já queria fazer um disclaimer é, nós vamos utilizar para desenvolver esse projeto o TypeScript. TypeScript é uma linguagem super neutra, qualquer desenvolvedor que entenda de orientação a objetos não vai ter dificuldade alguma para trabalhar. Eu também não vou usar nenhum recurso avançado ou alguma firula muito grande do TypeScript para não deixar a linguagem virar barreira durante o desenvolvimento desse projeto. E lembrando, pessoal, o nosso ponto aqui não está no entendimento da linguagem. Está no entendimento de como trabalhar com testes automatizados utilizando o TDD.

**[00:46]** Provavelmente, se você não é desenvolvedor que trabalha no dia a dia com TypeScript, mas você trabalha com Python, com Go, com Java, com .NET, com certeza absoluta, a sua linguagem de programação ela tem diversas suítes de teste pra você conseguir trabalhar e basicamente é uma adaptação, a nossa ideia aqui tá em você entender o trabalho ali com o test driven development legal? Então aqui no nosso caso, o que a gente vai fazer deixa eu só limpar aqui meu terminal a gente vai fazer o seguinte, a gente vai começar do começo, e o começo é npm init-y, ele vai gerar o nosso famoso package.json aqui pra mim, né? Outra coisa que eu preciso fazer é instalar as principais dependências aqui, né?

**[01:36]** E como eu vou trabalhar com testes, eu vou utilizar o Jest aqui pra isso. Então eu vou dar um npm install, menos menos save, traço dev, Jest, né? Que é o nosso cara de testes, a gente vai trabalhar com typescript, então ele precisa da parte de tipagem, ts, jest, né, pra ele conseguir trabalhar, e a gente obviamente precisa aqui do typescript aqui. Então vamos lá, ele vai baixar o mundo aqui e instalar o meu famoso NodeModules aqui dentro. Uma outra coisa que eu vou precisar aqui também é gerar um arquivo de configuração do nosso Jest. Por que eu estou dizendo isso? Porque o nosso próprio Jest ele precisa, na realidade, saber como que as coisas vão ser como que a gente busca os arquivos de teste no nosso computador então eu vou criar aqui mesmo um jest.config eu poderia dar um npm um npx ali no jest e tudo mais mas aqui o arquivo é tão pequeno que nem vou fazer dessa forma então esse cara aqui no final das contas, pessoal, a gente vai utilizar essa configuração.

**[02:48]** Um preset para mostrar que o Jest aqui vai trabalhar com TypeScript, com Node, e o principal ponto aqui é para ele dar um match em quais são os nossos arquivos que ele tem que rodar quando ele encontrar os nossos testes. Vão ser todos os arquivos que terminam com teste.ts, né? .test.ts são os caras que ele vai buscar. Perfeito? Outra coisa que a gente precisa aqui também é um tsconfig, né? Para as configurações mais básicas ali do TypeScript, tá? Esse arquivo eu tenho pronto, eu não quero ficar, na realidade, gastando tempo com o TypeScript aqui. Esse tsconfig.json basicamente é o arquivo base para o TypeScript funcionar.

**[03:35]** E o ponto principal aqui, na realidade, é esse cara aqui. Include, e a gente vai ter que criar uma pasta chamada src aqui dentro, onde a gente vai deixar todo o nosso código fonte. Nós também precisamos, aqui nesse nosso caso, no nosso package.json, falar aqui os scripts, quando a gente tem, quando for para testar algo, aqui está como, dessa forma, eu vou colocar apenas Jest. Então, quando eu dou um npm test aqui, ele vai rodar o Jest aqui para mim. Beleza? Então, eu acho que para a gente começar, eu acho que está super de boas aqui o nosso projeto. O nosso projeto, eu posso chamar ele de Booking, da forma como a gente preferir.

**[04:24]** Mas está aqui a nossa, vamos dizer, o nosso setup, a nossa brincadeira inicial pra gente iniciar, óbvio, né, pra gente começar a programar. Então, vamos nessa, porque tem bastante coisa aí pra gente ver.

---

← [Entendendo o projeto prático](../m03-implementando-o-sistema-de-reserva/f410-m03-a01-entendendo-o-projeto-pratico.md) · [Iniciando pelo range de datas](../m03-implementando-o-sistema-de-reserva/f410-m03-a03-iniciando-pelo-range-de-datas.md) →
