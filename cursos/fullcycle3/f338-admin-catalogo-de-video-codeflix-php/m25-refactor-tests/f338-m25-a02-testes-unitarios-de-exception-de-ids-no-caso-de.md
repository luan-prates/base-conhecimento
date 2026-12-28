---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 2
titulo: "Testes unitários de exception de ids no caso de uso"
duracao: "08:13"
status: transcrita
conteudo_id: 8717
video_id: "42186425-ceb7-4abb-9215-9d9f8d6e69f1"
temas: []
---

# Testes unitários de exception de ids no caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Boas-vindas ao módulo de refatoração dos testes](../m25-refactor-tests/f338-m25-a01-boas-vindas-ao-modulo-de-refatoracao-dos-testes.md) · [Utilizar dataproviders para testar exceções de ids nos casos de uso](../m25-refactor-tests/f338-m25-a03-utilizar-dataproviders-para-testar-excecoes-de.md) →

## Transcrição

**[00:00]** Então, começando aqui, vamos para os nossos testes, então. Vamos ver o que tem de testes, unitários, vamos ver aqui o nosso Use Case, vídeo, e nós temos aqui o nosso Create Use Case. Beleza, nós temos ele. Vou tomar um controle aqui para ficar com essa tela melhor para a gente. A gente tem uma cobertura de testes que é bem simplória por enquanto, porque apenas a gente testa tem esse teste aqui do nosso Input Output, e de teste mesmo por enquanto apenas esse, mas perceba que tem várias coisas que a gente tem que pegar, por exemplo, a gente tem que pegar Spice, tem muita coisa, tem muita coisa para testar. Então, vamos começar aqui então a fazer um novo teste, ou seja, a gente já pode testar as operações em si. Vou abrir aqui o nosso Use Case para ficar mais fácil a gente ver o que a gente fez lá. Antes de qualquer coisa, já abri aqui o nosso Use Case.

**[00:53]** Teste, deixa eu só renomear, aqui é para Unit Teste, eu não gosto só desse teste, não porque não é o nome da classe, tem que renomear o nome do arquivo também. A gente quer que é um teste unitário, faz muito mais sentido dessa forma. Não é aqui. Beleza. Já renomei o nome do arquivo, parou de me incomodar, aí a gente vai ter muita coisa para mandar aqui. Então, agora vamos ver as operações. O que a gente tem de operações? Então, a primeira coisa que acontece com o nosso próprio MetaExecute, ele valida os IDs. Então, agora vamos testar para ver se realmente está validando. Ou seja, a gente vai testar cada comportamentozinho aqui, ponto extremamente importante.

**[01:41]** Vou colocar um novo teste, é prática que depois a gente refatora esse teste aqui também, não só vai como deve refatorar esse teste, pensando também em estratégias de reaproveitar. Vamos colocar aqui um teste, validate, categorize, IDs. Ou seja, eu vou testar aqui o verdade, exception. É porque eu estou testando categorias, porque como a mesma lógica que é para inserir categorias, genres, etc, então se eu testar um, os outros já estão ok. Obviamente a gente pode ter um, eu vou trabalhar com o Provider nesses testes aqui, aí a gente poderia testar com outros dados, mas aqui no geral, testam um, o outro está ok. Vamos testar aqui o nosso receptor.

**[02:29]** Então, primeira coisa, a gente já tem o nosso Use Case, deixa eu copiar aqui. Aqui eu passo o nosso DTO de entrada. Aqui o nosso DTO de entrada. Aqui ele. Veja que o nosso DTO de entrada, olha aqui o nosso input, a gente coloca o título, descrição, as demais informações, e aqui a gente está passando um array vazio de categorias. O que a gente pode fazer? Eu vou permitir passar dinamicamente outras informações, de forma que a gente consiga manipular os valores. Então, eu posso receber um parâmetro array, que vai ser as categorias, e o valor de pool é vazio, de forma que não quebra os testes. Da mesma forma que eu tenho as categorias, eu posso receber os genres, vamos de categorias, IDs, para ficar bem claro. Genres, IDs.

**[03:19]** E os Cast Members, IDs. Perfeito. Agora eu pego essas variáveis e passo aqui de forma que fica dinâmica, para a gente utilizar esse nosso mock do DTO de entrada. Agora eu poderia fazer um nil também, não teria problema nenhum, porque aqui eu não estaria testando o comportamento do DTO, já que tem apenas dados públicos, ou seja, propriedades públicas, estaria tranquilo. Beleza. Vou rodar o teste só para desencarar a água de consciência, para ver se não vai quebrar nada. Acredita que eu estou ok. Está de tão ar ainda, daqui a pouco eu mostro o porquê, mas é justamente porque a gente não criou o nosso teste, aqui não tem a nossa seção. Deixa eu botar aqui no nosso teste, que a gente vai fazer agora. Que é justamente o nosso teste exception categories. Beleza.

**[04:05]** Agora nesse DTO de entrada, eu vou passar informações, mas perceba que esse nosso repositório, que é justamente o mock de repositório da categoria, ele está retornando um array vazio, porque o valor é TIFU. Então se eu passo alguma coisa no DTO de entrada, e como o repositório está retornando vazio, ele já vai estourar um exception, tem que estourar mesmo, exatamente esse é o comportamento que eu quero testar. Então logo, eu espero que tenha um exception aqui. Posso usar aqui um viz, expect, exception. Qual tipo de exception que eu quero? Um mod found, então mod found, exception. Está lá na nossa camada de domínio. Muito cuidado para não ir para a escada. Então estou esperando essa exception aqui.

**[04:53]** Beleza. Agora eu retorno que vai estourar um exception, porque no meu DTO agora, eu vou passar aqui, categoria IDs, ou um ID, beleza. Está lá aqui de novo. Tudo ok. Porque agora a gente passou, ou seja, estourou o exception, exatamente como tem que ser. E eu vou fazer mais uma coisa, que é o seguinte, nos outros testes eu não acabei testando a mensagem, mas tem dois cenários, onde eu tenho a mensagem para quando eu tenho dados duplicados, ou seja, tenho mais de um ID que eu estou passando, aí eu retorno a categoria, se passando categoria 1, 2, 3, por exemplo, é not found. Se eu passo apenas uma, eu falo categoria no singular, e passo o ID da categoria, not found.

**[05:39]** Então a gente tem esses dois cenários. E aqui passando o cenário single, então a gente pode usar aqui um viz, expect, error, message, ou seja, a mensagem, qual que é a mensagem de erro? Por enquanto, vou botar apenas um ID aqui, esse valor, então eu vou passar direto. Vou fazer assim, categória no singular, o ID, not found. Se não me engano, acho que é essa mensagem mesmo. Deixa eu fabricar o nosso base, base use case, para ver que a gente tem a nossa validação. Deixa eu deixar a letra maiúscula, tá tudo minúscula, perfeito. Então vai passar categória, e, beleza. É importante a gente fazer esse teste, porque aqui, veja que a gente fez aquela sacadinha lá do plural, singular, etc. Então é interessante a gente validar isso sim, inclusive a mensagem.

**[06:35]** Então vamos usar essa mensagem, exatamente como eu te mandei aqui, categória, falando com o ID da categoria, not found, que é a categoria que a gente passou aqui. Vou dar um ctrl alt r, para rodar esse teste aqui, passou, maravilha. Por enquanto, como eu não estou utilizando o DataProvider ainda, o que eu vou fazer? Eu vou duplicar este método, depois a gente vai mudar isso aqui, para não ter que ficar duplicando isso, chamar aqui só com nome diferente, porque é um método temporário, depois se a gente utilizar o DataProvider não sai disso. Agora eu vou testar a nossa mensagem, porém agora eu vou passar mais de um ID, outro ID aqui, ou seja, um ID2, logo aqui tem categórias, no plural, aqui eu passo o ID2, maravilha.

**[07:29]** Ctrl alt r, passou também. Para a gente testar aqui, eu vou tirar essa vírgula, só para a gente ver que a mensagem realmente está retornando. Então veja, aqui falhou, porque não falou exatamente a mensagem, que é esperada. Então essa é a questão de esses parâmetros, depois a gente vai trabalhar neles também. Ah, está aqui, já ficou aqui embaixo. Ele já está em outro ordem, acabou me confundindo. Mas percebam, está esperando isso, ou seja, retornou isso, mas nossa validação tem isso. Então, perfeito. Veja que realmente está ok. Volto aqui de novo, e maravilha.

---

← [Boas-vindas ao módulo de refatoração dos testes](../m25-refactor-tests/f338-m25-a01-boas-vindas-ao-modulo-de-refatoracao-dos-testes.md) · [Utilizar dataproviders para testar exceções de ids nos casos de uso](../m25-refactor-tests/f338-m25-a03-utilizar-dataproviders-para-testar-excecoes-de.md) →
