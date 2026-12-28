---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 5
titulo: "Conhecendo a aplicação escopo do CI"
duracao: "04:30"
status: transcrita
conteudo_id: 16851
video_id: "5e0dd0d5-b478-43f6-8c59-df4d50e62fa2"
temas: []
---

# Conhecendo a aplicação escopo do CI

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Primeira definição do Github Actions](../m09-continuos-integration/f405-m09-a04-primeira-definicao-do-github-actions.md) · [Montando step Build for CI](../m09-continuos-integration/f405-m09-a06-montando-step-build-for-ci.md) →

## Transcrição

**[00:00]** Nesta aula, vamos conhecer o projeto que será escopo da esteira de integração contínua. Eu criei um projeto nestjs como foi de praxe do curso, na pasta CI nestjs project. Não fiz nada além nesse projeto, não tem nenhuma regra de negócio, é a base apenas quando você tem o CLI dessa ferramenta, ele cria uma pequena API REST. Eu quero focar exatamente no que nós precisamos ver para entender o que vai acontecer na história de CI. Primeiro, óbvio, nós temos que ter um docker ignore. Eu peguei do que já foi criado aqui no curso. Nós tínhamos feito um exemplo com o docker init, então tem muita coisa sendo ignorada, principalmente a pasta .github e a nodemods. Essa pasta também tem que ser ignorada, porque senão Os workflows vão acabar indo também pra dentro da imagem. Enfim... Temos o Dockerfile de produção. Eu poderia ter outros aqui pra outros ambientes. Ele segue o mesmo padrão que nós já vimos aqui no curso.

**[01:16]** Nós vamos nos concentrar em três etapas. Uma primeira para o CI, que vai montar a aplicação com ferramentas de desenvolvimento, ferramentas de teste. Podemos rodar o que for necessário para poder avaliar se o projeto está ok. Tem a parte do Builder que vai fazer o npm build porque é um TypeScript que vai ser convertido para TypeScript. Ou melhor, um TypeScript que vai ser convertido para JavaScript que é o que roda no Node.js. E a parte final de produção que apenas consolida a variável de ambiente, copia NodeModules, o que foi gerado pela etapa anterior do Builder, e apenas o package.json que é necessário e depois acaba rodando a aplicação. É o mesmo padrão. Eu acrescentei um repositório privado justamente para poder mostrar no CI como se usa um secret, porque foi assunto também aqui do curso. Então tem uma tarefa aqui no CI que vai acabar montando um secret com o GitHub Token, vai fazer o clone e depois faz uma execução. Só que apenas com um exemplo poderia ser absolutamente removido. Também temos o docker-compose-dci depois eu vou entrar em mais detalhes sobre esse arquivo mas vamos só conhecer a ideia aqui a ideia é ter os containers necessários para subir essa aplicação e rodar todos os testes. Vou até mesmo ver se os containers estão rodando nessa versão específica. Então, eu coloquei um banco de dados comum, comum Postgres. Tem algumas configurações de limitação, depois nós vamos entrar nessa questão. E o próprio container do NestJS já aponta para imagem com nome oficial com a tag CI.

**[03:22]** Nós vamos ter uma step no GitHub Action que já vai montar a imagem nesse formato, mas eu poderia ter ela no registry. Se eu fizer um docker compose ele vai tentar primeiro baixar a imagem do registro caso contrário vai fazer o build apontando para o dockerfile de produção na target.ci ele não vai passar além daqui que é o que a gente precisa então juntar imagem e build pode ser interessante nesse contexto na verdade você pode usar isso em qualquer lugar. Aí tem outras configurações que nós vamos ver depois, eu não quero mostrar exatamente nessa aula. Então esse aqui é o nosso projeto, depois também vai ser agregado o arquivo do docker bake, porque nós vamos ter uma versão desse CI também que vai usar esse arquivo que acaba organizando vários tipos de focos, escopos de build que nós temos. Nós já vimos isso aqui também durante o curso.

---

← [Primeira definição do Github Actions](../m09-continuos-integration/f405-m09-a04-primeira-definicao-do-github-actions.md) · [Montando step Build for CI](../m09-continuos-integration/f405-m09-a06-montando-step-build-for-ci.md) →
