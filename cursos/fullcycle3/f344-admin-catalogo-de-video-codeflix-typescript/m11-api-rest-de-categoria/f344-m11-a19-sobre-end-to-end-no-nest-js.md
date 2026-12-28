---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 19
titulo: "Sobre end to end no Nest.js"
duracao: "04:17"
status: transcrita
conteudo_id: 11759
video_id: "cb48c198-ae1c-4a17-a8ec-520819762e70"
temas: []
---

# Sobre end to end no Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Iniciando configuração para testes end to end](../m11-api-rest-de-categoria/f344-m11-a18-iniciando-configuracao-para-testes-end-to-end.md) · [Iniciando testes end to end](../m11-api-rest-de-categoria/f344-m11-a20-iniciando-testes-end-to-end.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Conte na nossa saga que o nosso CodeFix faça de mim do catálogo. Nesta aula, eu quero ponderar algumas coisas sobre o manuseio do super-teste e também desse nível de abstração que a gente vai ter ali que criar do Nest para poder lidar com esse levantamento inteiro da nossa aplicação, que aí depois fica mais fácil para a gente poder seguir o fluxo dos nossos end-to-end. Então, bora lá para o VS Code. Vou usar como exemplo o próprio app E2E-SPEC que está aqui, que vai testar aquela rota padrão para ver se tem um Hello World. A gente já tinha visto no curso que tem uma parte no Nest para poder criar um módulo de teste. Aí são as mesmas configurações de um ArrobaMódulo.

**[00:47]** Nós podemos importar módulos, importar controllers, importar providers e fazer o que a gente quiser aqui e depois faz o compile, tem o módulo disponível. Até aqui, a gente já tinha utilizado bastante. A partir que eu tenho esse módulo, eu posso fazer aqui um get e acessar os serviços ali que já foram gerados. Mas quando a gente está falando de um end-to-end, a gente quer levantar a aplicação do Nest. Então, vai envolver criar um módulo de teste Então, vai envolver criar uma instância de uma aplicação executando um createNestApplication e o init.

**[01:33]** Isso aqui vai fazer com que gere-se a instância de uma aplicação Nest. A aplicação gerencia todos os módulos. Então, já estou no outro nível. E o init faz com que se executem os eventos ali do framework para ele poder montar tudo. Se a gente quisesse literalmente levantar o Nest aqui, eu poderia fazer um app.init aqui e colocar na porta 3.000 e ele vai rodar. Mas a gente não vai fazer isso aqui. Quem vai fazer essa situação de rodar o projeto? A gente vai rodar ele para valer na hora de executar o end-to-end e o end-to-end vai ser o super-teste.

**[02:23]** O super-teste está recebendo esse gethttpserver que, nesse caso aqui, vai pegar a instância de http-server do Express e é compatível ali, na verdade, porque ele recebe uma instância de um http-server do Node que o Express implementa no final das contas. Então, ele inicia isso e depois a gente faz a chamada e aplica as nossas expectativas. Então, a ideia vai ser sempre essa. Observe aqui que, nesse teste end-to-end, está se passando o appmodule e a gente vai usar isso em todos os nossos testes. Eu não vou querer passar somente o categoriesmodule, não, eu quero levantar a aplicação inteira para poder fazer os meus testes, porque a gente está avaliando toda a integração, toda a nossa aplicação.

**[03:18]** Então, eu quero levantar tudo para poder fazer aquelas chamadas de categoria e aqui a gente está avaliando não somente a execução de categoria, mas todo o processo que está acontecendo ali. Por isso que esse teste end-to-end, ele está lá no topo da pirâmide, ele é custoso, porque eu tenho que levantar todo o framework, a cada teste ele vai destruir também o framework e destruir vai envolver destruir variáveis, quebrar conexões e um monte de outras coisas, isso várias vezes a cada teste que a gente tiver. E isso vai representando um custo de tempo para a gente. Beleza, então, eu vou deixar esse arquivo aqui como referência, mas a gente vai tirar ele depois, porque se está na hora de executar os testes, ele vai ficar dando erro, a gente pode usar ele como referência para poder criar os outros.

**[04:13]** Então, bora criar os nossos end-to-end, é isso aí e até a próxima.

---

← [Iniciando configuração para testes end to end](../m11-api-rest-de-categoria/f344-m11-a18-iniciando-configuracao-para-testes-end-to-end.md) · [Iniciando testes end to end](../m11-api-rest-de-categoria/f344-m11-a20-iniciando-testes-end-to-end.md) →
