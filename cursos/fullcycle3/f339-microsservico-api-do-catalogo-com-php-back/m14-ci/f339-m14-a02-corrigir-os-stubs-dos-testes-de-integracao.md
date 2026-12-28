---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CI"
aula: 2
titulo: "Corrigir os stubs dos testes de integração"
duracao: "03:32"
status: transcrita
conteudo_id: 11412
video_id: "4004649f-7f2f-4493-bd6e-8539ef42af3e"
temas: []
---

# Corrigir os stubs dos testes de integração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CI](f339-m14-ci.md)

← [Boas-vindas ao módulo de integração contínua](../m14-ci/f339-m14-a01-boas-vindas-ao-modulo-de-integracao-continua.md) · [Criando workflow do github actions com elasticsearch](../m14-ci/f339-m14-a03-criando-workflow-do-github-actions-com.md) →

## Transcrição

**[00:00]** Um ponto extremamente importante que a gente fez mais testes nas prévias, só que a gente rodou testes de forma individual. Porém as novas features que a gente fez, acabou no fim que gerou erros. Por isso é importante ter mesmo, ter um processo de CI, uma pipeline CI para rodar nossos testes sempre que a gente sobe para o GitHub, por exemplo. Então o que eu vou fazer aqui agora? Eu vou rodar nossos testes para verificar se aquelas alterações que a gente já fez antes, elas quebraram alguma coisa. E provavelmente quebrou porque a gente rodou os testes de forma individual. Pode ser um PHP Archer mesmo, PHP Archer Maker, só para a gente ver. Veja que tem alguns erros aqui, é importante a gente atacar esses erros agora.

**[00:50]** O primeiro é em relação ao nosso contrato do Elasticsearch que a gente criou, porque essa classe que implementa ele, que é justamente a que está dando erro no teste em si, que gerou o teste, mas enfim. Se a gente olhar aqui, vamos pegar esse contrato, pegar aqui o nosso Elasticsearch client interface. Veja que a gente criou um novo método nesse cara. E por que está dando um erro? Porque a gente criou alguns stubs lá no nosso teste de integração que implementa essa interface. E a gente criou tantos stubs e também criou uma classe anônima no teste, que é justamente nesse teste que ele está causando o erro aqui. A gente pode até abri-lo aqui, para chegar nele.

**[01:38]** Esse aqui é onde que gerou o erro, veja que a gente tem a nossa classe anônima, essa aqui, que ela implementa essa interface. Como ela implementou essa interface, a gente criou um novo método da interface, então faltou implementar esse método aqui. Então esse é um erro. Vamos que a gente corrige essa nossa classe anônima, implementando aqui, e aqui eu vou simplesmente dar um show, dar um exception aqui, new exception, só pra falar que não foi implementado aqui, eu nem preciso desse cara aqui por enquanto. Aqui já resolve um dos erros, vamos salvar aqui de novo, pqp add some test, estou rodando aqui, podia utilizar obviamente a sécula de atalhos, veja que ela já acabou o erro, agora a gente tem um outro erro aqui, que é nesse cara, nosso lsqsearchtub, que a gente pode atacar nele.

**[02:40]** Então veja, a gente tem um stub aqui e não implementou o nosso método create, então vamos pegar esse método e implementar ele aqui. Aqui eu vou simplesmente, como é um stub, e ele retorna, aliás ele nem retorna nada, embora eu não especifiquei o tipo de retorno, eu simplesmente vou fazer um echo, indexCurator, tanto faz, só pra ter implementação aqui. Pronto, nosso stub está bonitinho, está feito. Vou rodar aqui o nosso teste novo, vou utilizar o tag de atalho, se não me engano, acho que eu coloquei alt L para rodar todos os testes, é isso mesmo, pronto, então com isso a gente resolveu os problemas dos nossos testes, então é isso aí e bora continuar.

---

← [Boas-vindas ao módulo de integração contínua](../m14-ci/f339-m14-a01-boas-vindas-ao-modulo-de-integracao-continua.md) · [Criando workflow do github actions com elasticsearch](../m14-ci/f339-m14-a03-criando-workflow-do-github-actions-com.md) →
