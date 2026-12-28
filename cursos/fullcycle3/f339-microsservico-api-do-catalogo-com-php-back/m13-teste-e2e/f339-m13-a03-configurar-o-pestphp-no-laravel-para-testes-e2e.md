---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 3
titulo: "Configurar o pestphp no laravel para testes e2e"
duracao: "05:51"
status: transcrita
conteudo_id: 11404
video_id: "f5fc5b15-8a2b-4581-adc6-e31ec60a7c52"
temas: []
---

# Configurar o pestphp no laravel para testes e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Atualizar a versão do pestphp](../m13-teste-e2e/f339-m13-a02-atualizar-a-versao-do-pestphp.md) · [Testes e2e api de listar categorias](../m13-teste-e2e/f339-m13-a04-testes-e2e-api-de-listar-categorias.md) →

## Transcrição

**[00:00]** E agora então nós vamos fazer o nosso teste de end-to-end para ver como está a nossa dinâmica. Então, os nossos testes de end-to-end ficam aqui dentro de testes, que vai ficar dentro de feature, obviamente. Lembrando que a gente sempre vai considerar que já tem os dados no Elasticsearch, porque aqui a gente vai bater no Elasticsearch, inclusive no nosso processador de CI, a gente pode e vai subir um container do Elasticsearch, e lá no Elasticsearch a gente pode simplesmente pegar os dados desse dump, que já tem os comandos que faz isso, e subir esses dados para lá. De forma que a gente sempre vai ter dados para conseguir fazer os testes, é bem importante. Nossos testes aqui para a gente testar tanto na nossa esteira de produção, ou seja, na nossa esteira de entrega, no nosso processo de CI. Enfim, então vai ficar aqui dentro de feature, nossos testes de integração e nossos testes de end-to-end, porque aqui a gente pode bater, seja no banco de dados, seja no Elasticsearch e por aí vai.

**[00:53]** Então aqui a gente tem um pequeno exemplo, porém esse exemplo aqui está um expect true to be true, enfim, não faz nada. A gente pode ter algo mais real, que por exemplo, aqui eu posso pegar e fazer um this get. Esse get vai fazer uma requisição em um url do nosso projeto, no caso é o url barra. Isso aqui vai dar um erro, e esse erro aqui vai por mim, não trabalho gigantesco até achar que é esse erro aqui. Então vamos rolar aqui só para ver esse teste falhar. Eu vou abrir apenas esse teste, eu vejo que o nosso método get não existe, e falo, você usou essa function uses para usar as classes que a gente precisa? A solução seria, por exemplo, fazer aqui um uses, ou seja, a solução para ter disponível o método get, não uses, nesse nosso test case.

**[01:44]** Então faço aqui um test case, isso. Então se eu faço isso, já estou utilizando esse test case, estend nosso base test, que vem desse cara aqui, e teoricamente deveria funcionar, teoricamente. Então se eu rodo aqui, veja que agora está falando que o nosso método get não existe. A gente tem outro ponto na mão. Então, a implementação em si está certa. Eu posso utilizar o método get, ou getJSON, dá na mesma. Vai falar que não existe. Olha lá, está falando que o nosso método getJSON não existe. Mas aqui está ok. Então, eu só vou remover antes qualquer coisa isso daqui, para não ter que utilizar esse cara em todos os testes que a gente fizer. Ou seja, se a gente tiver 30 classes de testes, seja de integração ou end-to-end, uma forma de fazer isso de uma forma mais simples, eu venho aqui nesse próprio teste, e aqui nós temos o exemplo que eu mostro, que é o postseuse, e ele vai aplicar tudo o que eu usar aqui, nos nossos testes de caso, nesse caso aqui, de feature.

**[02:49]** Então como que ele sabe que é o teste feature? Vamos olhar aqui no nosso phpunit.xml, tem aqui, os nossos testes de feature, que está aplicado tudo dentro desse nosso path aqui, testes feature, basicamente assim. Então é só isso que eu preciso. Lembrando que para funcionar dessa forma aqui é importante ter a última versão do php instalada, ou seja, a última versão do patch php instalada, e é isso. Então automaticamente já vai aplicar essa classe lá dentro. Então já é um ponto a menos. Mas, por que ainda não está funcionando? Ou seja, não está reconhecendo esse nosso getJSON? Porque, se a gente vier nesse nosso testcase, e eu demorei bastante para achar esse bugzinho, não é bug, porque ele entende aqui que a gente está trabalhando simplesmente com a aplicação php puro.

**[03:34]** Mas, a gente vai estar trabalhando com uma aplicação, que no caso é, uma aplicação larval. Então eu vou dar um testcase, e o testcase que eu vou importar, deixa eu ver aqui, eu só acho o namespace dele, ele é o do próprio larval, que é esse daqui, este. Vamos abrir aqui para base test, e é isso. Então com isso a gente tem disponível o nosso método get, o getJSON e por aí vai. Então o nosso feedtest agora já está ok. Vou dar um CTRL J, olha só, já está passando, pelo menos já rodou, já deu um outro erro aqui, porque a gente voltou a fazer alguma declaração, enfim. Ah tá, e aqui como a gente está utilizando esse nosso cara é clarão, faltou a gente utilizar esse createApplication, ou seja, essa create aqui.

**[04:21]** Vamos precisar dar um use nela, use createApplication, que com isso faz o load da aplicação larval, isso é bem importante, e se eu rodo de novo, olha só, já está passando, só falou que a gente não tem nenhuma assertão, então vamos usar uma assertão. Eu posso usar mais ou menos uma variável chamada response, e aqui eu posso usar um response, e aqui eu posso verificar, por exemplo, assertStatus, e aqui eu verifico se o status, por exemplo, foi de 200, deixa eu só mudar o nome dessa boneca, é errado, response. Rodo de novo, passou, já está funcionando.

**[05:07]** Com isso agora a gente já consegue fazer nossos testes de fim, assim como tem que ser. Eu posso trocar isso aqui, por assertOK, que dá na mesma. Ele já espera o status de 200. Passou também, então está funcionando. Ou eu poderia simplesmente vir aqui, e amplificar. Deixa assim. Está aí, o nosso teste de Bonefire muito mais simples. Como a única assertão que eu estava fazendo, já encadeio todas as chamadas metas aqui. Então o nosso switch test agora está prontinho para a gente fazer os nossos testes de end-to-end. É isso aí, e bora para a prática.

---

← [Atualizar a versão do pestphp](../m13-teste-e2e/f339-m13-a02-atualizar-a-versao-do-pestphp.md) · [Testes e2e api de listar categorias](../m13-teste-e2e/f339-m13-a04-testes-e2e-api-de-listar-categorias.md) →
