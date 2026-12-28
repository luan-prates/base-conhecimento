---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 2
titulo: "O que foi feito"
duracao: "04:06"
status: transcrita
conteudo_id: 13642
video_id: "9032bb76-0e08-41a4-ba03-c9a26ad96a3c"
temas: []
---

# O que foi feito

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Rodar com remote container e atalhos de testes](../m14-final/f340-m14-a01-rodar-com-remote-container-e-atalhos-de-testes.md) · [Criando a API](../m14-final/f340-m14-a03-criando-a-api.md) →

## Transcrição

**[00:00]** Uma verdade seja dita, esse nosso projeto tem muita coisa repetida, ou seja, muita tarefa que a gente já fez, explorou, e eu deixei isso bem claro. Por exemplo, a gente tem ali toda a nossa gestão de planos, de custos, de usuários, enfim, temos vários use cases. O que eu fiz aqui para adiantar? Nada diferente do que a gente já tinha feito, eu implementei todos os use cases. Temos aqui, já tinha o de plano, que eu mostrei bem detalhadamente, então se você viu o de plano você consegue usar qualquer outro, não tem nada diferente do que já foi feito. Tem de usuário, o de usuário é um pouquinho mais avançado, porque a gente trabalha com eventos de domínio, e eu mostrei isso, então foi mostrado, é o único que tem um diferencial a mais, o restante é tudo padrão. Aí eu acabei criando aqui de user subscription e subscription transaction, então você olha aqui, tem aqui os use cases, tem aqui para criar, eu criei apenas o de criar, se você quiser criar, por exemplo, o use case de atualizar, dá na mesma, mas veja aqui, o grande ponto, é que não tem nada diferente do que a gente já viu.

**[01:04]** Veja que está bem organizadinho aqui, temos o nosso metadequilt, tem o de show de entrada, tem o de show de retorno, aqui a gente cria a nossa entidade, ou seja, chama o repositório para criar o registro no banco, trabalhando com inversão de dependência, tudo aquilo que a gente fez certinho, beleza. Aqui eu só quebrei em partes esse código aqui, que é o mais complexo, de certa forma, porque a gente cria a entidade subscription, veja que está bem nomeado, seguindo bem a risca aqui o OpenCode, onde nossos métodos estão bem simples, com nomes bem coerentes, cada um fazendo uma pequena parte do que faz, não só o OpenCode, mas o Solid também, com princípio de responsabilidade única e etc. Então a gente cria a entidade de usuário, cria a nossa entidade de custo de plano, porque para criar a nossa subscription, eu preciso do usuário e do preço do plano que ele está assinando, certo?

**[02:00]** Bonitinho, veja que está bem organizadinho, bem fácil de entender esse código aqui, nada de diferente do que a gente já viu, e também tem os testes para ele, então você pode dar uma conferida nos testes para ver como ficou. Testes, Features, aqui o nosso, deixa eu apagar esse API, não tem teste da API ainda, LandCore, está aqui, Subscription, tem aqui com o mesmo nome, só com o sufixo teste, e aqui a gente testa a criação. Veja que está aqui, tudo certinho. Outra coisa que foi feita também, é lá no nosso AppSourceProvider, a gente cria o nosso RepositorServiceProvider, aí tem aqui a inversão de dependência, a inversão de dependência, temos aqui o nosso bind, ou seja, toda vez que a gente injetar uma interface, eu troco essa interface para uma classe concreta, justamente a inversão de dependência, então lá no meu UseCase a gente tem que injetar na interface, mas aqui o Laravel vai entender que eu preciso injetar este cara aqui, ClientCostRepositor, a gente já viu isso também.

**[03:08]** Enfim, então se um dia eu precisar trocar essa classe aqui, eu basta simplesmente trocar a classe e não preciso mudar no meu UseCase, ou seja, eu altero a camada de baixo, você já vê aqui, eu consigo mudar essa camada daqui sem afetar nosso UseCase, especialmente sem alterar nossas entidades. Então, o que foi feito é isso, está nessa BranchChangeCourse, pode ver que nada diferente do que a gente já fez. Ressalto isso para ficar bem claro. Com tudo que está aqui, a gente já fez com uma strata anteriormente. Então, para não ficar um trabalho muito repetitivo, ter muitas aulas ensinando muito do mesmo, eu acabei trazendo isso aqui, você pode ver que está bem coerente com aquilo que a gente já fez. Tem os Databases também, o que faltava, está aqui de Subscription, de User, bem mesmo a pegada de plano que a gente já tinha feito.

**[04:02]** É isso aí, o que a gente precisa é ir. Bora continuar.

---

← [Rodar com remote container e atalhos de testes](../m14-final/f340-m14-a01-rodar-com-remote-container-e-atalhos-de-testes.md) · [Criando a API](../m14-final/f340-m14-a03-criando-a-api.md) →
