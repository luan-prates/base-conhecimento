---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Testcontainers"
aula: 9
titulo: "Como parar e remover containers do testcontainers"
duracao: "03:40"
status: transcrita
conteudo_id: 13794
video_id: "e3ececb7-04d6-4fff-823a-333bf6ffb9af"
temas: []
---

# Como parar e remover containers do testcontainers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Testcontainers](f345-m05-testcontainers.md)

← [Melhorias no helper de iniciar o elastic search com test containers](../m05-testcontainers/f345-m05-a08-melhorias-no-helper-de-iniciar-o-elastic-search.md) · [Testcontainers de dentro de um container - parte 1](../m05-testcontainers/f345-m05-a10-testcontainers-de-dentro-de-um-container-parte-1.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos a nossa API do catálogo. Eu quero passar uma dica também muito legal para que você tenha mais produtividade e gerenciamento dos seus testes containers, porque à medida que a gente vai usando esses testes, levantando os containers, ainda mais com reuso, por qualquer motivo, a gente quer matar só os containers do teste containers. Às vezes você tem outros containers rodando você só quer matar esses caras e tem muitos ali pra poderem terem parados. E aí é complicado você fazer docker stop, pegar o id de todo mundo e ficar parando. Na verdade tem um comando que a gente pode fazer com o docker que eu posso tanto parar esses contêineres quanto removê-los de uma forma bem simples. Então, bora aqui para a tela.

**[00:51]** Eu vou colocar esse comando aqui, justamente esse carinha. Que é um docker stop. E com o docker ps eu posso listar aqui apenas os IDsids com menos q e fazer um filtro baseado num filtro que é o label ali do container então todo container como eu já tinha avisado pra vocês nas aulas anteriores ele vai ter um label vai ter um igual org test containers igual a true então eu consigo fazer só o filtro aqui eu tenho esse container que estava dando aqui em cima. Se eu quiser... Na verdade eu peguei aqui o comando, mas eu tenho o docker stop test, que é esse carinha aqui.

**[01:39]** Eu já uso ele para não ter que digitar esse comando. Se eu quiser remover os containers, é só fazer com o rm. Normalmente eu acabo fazendo um docker container prune mesmo para poder matar. Faço o stop, depois faço um prune quando eu não quero, porque vai ficando lixo ali e aí você quer remover todos os containers. Mas a gente sempre precisa lembrar que essa informação label é muito mal utilizada, na verdade. A gente pode dar uma olhadinha aqui na extensão docker. Como é que eu vejo aqui o container que está rodando? Vou usar pelo próprio VS Code mesmo, porque a gente pode fazer um inspect, né? Aqui está a inspeção, os metadados do container, tem vários labels associados ali, então a gente vai ter alguma coisa de test containers aqui, que é esse labelzinho.

**[02:45]** então esse aqui indica que ele foi criado pelo testcontainers aqui o hash que é usado lá no ifreuse a linguagem que está sendo usada é o node e a versão do testcontainers que está sendo utilizado então só da gente pegar essa informação aqui já é suficiente para poder identificar esses containers então crie um label, faça alguma coisa que facilite porque você vai me agradecer aquela velha frase, faça isso e me agradeça amanhã, porque depois fica chato ficar fazendo isso várias vezes, às vezes você está configurando aqui um helper, vai criando várias instâncias do container que você não está usando ainda, tem que ficar parando isso, enfim, Então, torna o seu trabalho bem fácil. Maravilha, pessoal. Então, agora a gente vai para a última parte aqui, que é para poder fazer a integração com o Test Containers, rodando de dentro de um container com Docker e ainda com o Dev Container do VS Code.

**[03:37]** Então, é isso aí. E até a próxima.

---

← [Melhorias no helper de iniciar o elastic search com test containers](../m05-testcontainers/f345-m05-a08-melhorias-no-helper-de-iniciar-o-elastic-search.md) · [Testcontainers de dentro de um container - parte 1](../m05-testcontainers/f345-m05-a10-testcontainers-de-dentro-de-um-container-parte-1.md) →
