---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 11
titulo: "Criando repositório buscável em memória para Categoria"
duracao: "10:36"
status: transcrita
conteudo_id: 11556
video_id: "c805877d-25c2-4c4d-a5fb-f077f1903c7e"
temas: []
---

# Criando repositório buscável em memória para Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Testando buscas do repositório em memoria](../m05-categoria-repositorio/f344-m05-a10-testando-buscas-do-repositorio-em-memoria.md) · [O que são test data builders](../m06-categoria-test-data-builder/f344-m06-a01-o-que-sao-test-data-builders.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuamos essa saga aqui do nosso CodeFlix, assistindo o catálogo. Na última aula, nós testamos ali o nosso repositório buscável, que tem ali aquele método search. E agora nós podemos implementar o repositório em memória que tem a busca ali junto com a categoria. E a gente vai ver depois como que isso vai ser útil nos testes unitários que a gente vai ter ali com os use cases, com os casos de uso, com controllers, etc. Então, bora implementar esse repositório buscável aqui com a categoria. A gente tem aqui o nosso category em memory repository. O que eu quero falar para vocês também é o seguinte, que não é obrigado que todo repositório tenha ali a busca. Então, por isso que eu fiz essa separação, porque, às vezes, algum repositório que é bem simples, que não precisa dessa busca, você não coloca, você não habilita isso de forma desnecessária.

**[00:53]** Então, aqui, a gente vai colocar o in-memory searchable repository. Ele vai exigir aqui que a gente implemente algumas coisas. Então, vamos aceitar aqui a implementação dele. Então, eu tenho que... Sou obrigado, porque a nossa distração não sabe como ela vai filtrar. E aqui o getEnt, que já é o próprio category, que aqui já está ok. Então, na hora de eu fazer aqui o meu filtro, eu recebo uma coleção de categorias, eu vou filtrar por uma string. Aqui na categoria, eu não quero fazer outra forma de filtro.

**[01:40]** Então, lembra lá no nosso repositório buscável aqui, que a gente fez um filter? Melhor, no test, né? Se a gente não tiver nada em filter, retorna. Eu vou usar não somente isso, mas como a parte de baixo também de filtragem. Então, se eu não tiver nada em filter, eu vou retornar a items. Agora, se eu tiver alguma coisa em filter, então, a gente pode deixar a mesma lógica sem o price, que é a mesma coisa. Pronto. Agora, ele está chiando aqui comigo, por conta que a gente não tem aqui uma promessa nessa retornada, só colocar o async e resolveu o nosso problema.

**[02:39]** Agora, outra coisa que eu quero fazer também é em relação ao sort. Vamos dar uma olhadinha aqui no nosso repositório. Ele está fazendo aqui essa busca, ou melhor, essa ordenação, ele já tem a lógica ali embasada, mas a gente poderia fazer aqui uma questão que seria interessante em relação à categoria ou qualquer outra entidade. Se eu não passar nada no filtro, que tal a gente, ou melhor, se eu não passar nada na ordenação, que tal a gente já ordenar de forma decrescente pela data de criação? Porque a gente pega os últimos registros criados, isso vai ser muito bom para todo mundo que está fazendo a filtragem, essa ordenação de forma padrão.

**[03:24]** Então, a gente pode fazer um override do apply sort. Então, eu vou receber aqui os itens. O sort, que vai poder ser o campo lá, que é uma string ou nu, que eu não sou obrigado a filtrar, e o sortdir, que é uma instância de sort direction, ou nu também. Sempre a gente está trabalhando aqui de forma flexível. Então, eu poderia olhar, se eu tiver sort, beleza. Então, a gente vai fazer aqui uma operação ternária, aplicando o sort do parent, passando aqui os parâmetros.

**[04:22]** Caso contrário, a gente faz um super apply sort, eu posso passar aqui os itens com o campo que eu quero ordenar, que é o createdAt, e o sortdir vai ser desk. Se eu não passar nada, então, se eu não tiver uma ordenação padrão, ele vai fazer isso. O que ele está deixando aqui comigo de erro é por conta da promessa, mas aqui já está ae sink. Vamos colocar aqui em cima o que está faltando, são os campos que eu posso buscar. Então, tem o sort both fields, que vai ser o nome, e também eu posso buscar pelo createdAt.

**[05:08]** Vou deixar isso aqui bem claro. Também eu posso, ou melhor, ordenar tudo, sempre lembrando da busca, mas a ordenação. Mas eu posso querer mudar e ver os mais antigos primeiro também. Agora, por que ele está chiando aqui comigo se eu estou devolvendo... colocar aqui, estou devolvendo uma promessa de categories. É justamente isso. A não ser que eu não tenha importado o category. Está importado aqui, eu tiro esse camaradinha. Ele está falando que a categoria aqui não está sendo... plenamente aceita por ele.

**[05:56]** Ele está falando ali, ele está falando ali, está faltando length, pop e tal, ele não está concordando com isso aqui. Na verdade, eu viajei aqui, não tem esse ae5, o nosso applySort não está trabalhando com promessa. Então, aqui eu posso até retirar, deixar mais simples para ele usar a inferência. Pronto, está aqui então o nosso repositório em memória. Todo repositório em memória de qualquer entidade, mesmo lá do vídeo, a única coisa que vai acabar mudando é o applyFilter. Então, fica muito bom de a gente ter esse tipo de abstração. Eu quero puxar aqui o teste, que é mais do mesmo do que a gente já viu aqui. Eu vou colocar ele dentro aqui da pasta DB também. Então, a gente vai ter um category em memory.repository.spec.ts.

**[06:49]** Até bom ver se esse outro teste que eu tenho aqui vai... Inclusive, tem coisas que a gente vai ver depois. Vai tendo um spoilerzinho aí também, para vocês poderem ter um gostinho. Deixa eu tirar essas coisas daqui. E aqui vamos criar uma... categoria, aqui também. Depois a gente vai trabalhar aqui com um conceito que vai ficar bem interessante... de usar a entidade em outras camadas. Isso aqui é um problema que a gente vai ter depois. Então, vamos... criar aqui dessa forma. Esse faker, por enquanto, eu não preciso.

**[07:37]** E aqui também, a gente vai ter um conceito que vai ficar bem interessante. Esse faker, por enquanto, eu não preciso. E aqui também, eu posso pedir... para ele gerar essas entidades para mim com a data de criação. Aqui também. Só que eu tenho que somar mais um, né? Aqui eu vou pegar... a minha data. Com o getTime, eu consigo somar mais alguns milissegundos ali, para que a gente possa fazer aqui um teste...

**[08:28]** de ordenação pela data de criação. E que ele deve gerar para mim com... a minha data. O faker e o 200. E a importação aqui está... diferente. Vamos ver se o nosso teste vai passar. Passou tudo aqui. Então, na hora de testar, eu quero fazer aquela mesma coisa que eu fiz no teste da busca. Eu quero testar quando eu não passar nada. Então, ele vai ter que chamar lá o item.filter. A gente faz um spy nele para poder garantir que isso é importante aqui no nosso teste unitário, que ele, na verdade, não chamou, porque a gente vai passar nu aqui no applyFilter.

**[09:20]** Quando eu passar, a gente vai ver também o que ele vai filtrar. Se eu filtrar por teste, ele vai filtrar os dois de cima. Se eu não passar nada no sort, aí ele vai ordenar pela data de criação. Então, dessa forma aqui, eu tenho uma data de criação para a primeira categoria, outra que vai ser mais 100 e outra mais 200. Então, na hora que eu passo nu e nu aqui para o sortdir, ele vai ter que ordenar de forma contrária, porque essa aqui foi a última criada. Então, essa é a estratégia aqui de poder criar uma data diferente da outra. Quando eu busco por nome, então, como que vai ser a ordenação? Pronto. Então, nós temos aqui o nosso cenário já pronto para a nossa categoria em memória, pessoal.

**[10:18]** Esses testes aqui, vejam, não custa nada. A gente já vai replicando ele para as outras entidades também quando você vai fazendo, mas o legal é, depois a utilização, como eu já falei, a gente vai ver muito isso lá nos useCases. Então, vamos continuar a nossa saga. É isso aí e até a próxima.

---

← [Testando buscas do repositório em memoria](../m05-categoria-repositorio/f344-m05-a10-testando-buscas-do-repositorio-em-memoria.md) · [O que são test data builders](../m06-categoria-test-data-builder/f344-m06-a01-o-que-sao-test-data-builders.md) →
