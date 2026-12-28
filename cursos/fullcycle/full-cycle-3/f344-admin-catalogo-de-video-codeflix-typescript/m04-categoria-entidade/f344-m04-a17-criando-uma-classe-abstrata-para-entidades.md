---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 17
titulo: "Criando uma classe abstrata para entidades"
duracao: "04:01"
status: transcrita
conteudo_id: 11491
video_id: "c8dba89d-799f-42e2-8eaf-05eb9b0c3522"
temas: []
---

# Criando uma classe abstrata para entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Criando asserção personalizada para testar as invalidações](../m04-categoria-entidade/f344-m04-a16-criando-assercao-personalizada-para-testar-as.md) · [Desafio - Criando projeto e entidade Categoria - Administração do Catálogo de vídeo com TypeScript » Criando projeto e entidade Categoria](../m04-categoria-entidade/f344-m04-a18-desafio-criando-projeto-e-entidade-categoria.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuamos essa saga aqui no nosso CodeFlix, nosso admin do catálogo. A última coisa que a gente vai fazer aqui no capítulo é criar uma marcação para entidades. A gente não tem marcação lá para objetos de valores. Criar a marcação para entidade também vai ser muito bom, porque a gente tem comportamentos abstraídos ali numa classe abstrata e depois também para criar certas estruturas que vão aceitar uma entidade de forma mais genérica. Aí a gente tem essa abstração que pode passar, tem que ser do tipo Ent que não importa qual é a entidade. Então vamos aqui para o VSCode, para a gente poder fazer isso, a gente vai fazer isso no domínio de Shared. Nós vamos criar o Ent.ts e vai ser muito simples. Então a gente vai ter aqui uma classe abstrata, que vai ser essa entidade e eu quero aqui forçar com que cada entidade tenha o método TrueJSON, que vai expor qualquer coisa. Tendo um TrueJSON é fácil para poder fazer debug e mais um monte de outras coisas. E quero também um outro método abstrato que vai ser o GetEntityId.

**[01:10]** A gente já viu que toda entidade ela vai ter o Ent.id. Isso aqui também às vezes quando a gente tem uma estrutura mais genérica que vai manipular ali, ele não sabe qual é o nome do ID da entidade. Então a gente vai acabar forçando com que todo mundo tenha ali pelo menos um getter com o Ent.id apontando para o ID da própria entidade. Ele é um objeto de valor. Então agora a gente vai chegar aqui e fazer assim, ExtentEntity, então ele vai exigir que eu implemente os dois. Então esse camaradinha aqui vai aqui para baixo, ele pode ser o primeiro aqui e o TrueJSON já satisfez. Então nesse caso eu vou retornar aqui o quê? CategoryID. Beleza. O que ele está achando aqui comigo?

**[02:07]** Ah, que agora tem um super aqui em cima, né? Como tem a extensão eu tenho que ter o super. Pronto. Então isso aqui é muito legal porque quando eu sei da categoria eu sei que se ela é entidade, eu sei que é objeto de valor, daqui a pouco vão vir também agregados, depois tem domain service. É interessante que a gente deixe isso marcado. Isso é a linguagem do nosso projeto. Quando a gente trabalha com DDD, fora do código também, a gente conversa sobre entidade, sobre objeto de valores. Então também a gente está colocando esse idioma dentro do nosso projeto. Isso faz total diferença para tornar esse projeto mais entendível por todos, para que a linguagem de desenvolvimento, o código fonte, esteja falando a mesma língua também do DDD. Então aqui depois você vai acrescentando outras coisas conforme for necessário. A gente vai ver também que principalmente no agregado vão ter outros comportamentos interessantes que vão ser agregados também e vão ser incorporados as próprias entidades que vão ser esses agregados, mas a gente não vai falar disso nesse momento. Mas maravilha! Vamos só rodar aqui de praxe o npm run test e ver se tem algum problema. Essas aqui são coisas do meu CXPEL. Isso aqui não importa, não tem outros problemas identificados aqui pelo VS Code. Então eu posso até fazer aqui um npx run, ou melhor, npx tsc, menos menos, no emit, só pra ver se tem

**[03:48]** alguma coisa de tipar. Já está tudo certinho, tudo nos strings. Vamos agora para os repositórios, ou melhor, para o repositório da entidade categoria pessoal. Então é isso aí e até a próxima!

---

← [Criando asserção personalizada para testar as invalidações](../m04-categoria-entidade/f344-m04-a16-criando-assercao-personalizada-para-testar-as.md) · [Desafio - Criando projeto e entidade Categoria - Administração do Catálogo de vídeo com TypeScript » Criando projeto e entidade Categoria](../m04-categoria-entidade/f344-m04-a18-desafio-criando-projeto-e-entidade-categoria.md) →
