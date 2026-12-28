---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 13
titulo: "Testando método para filtrar pelas regras de autorização"
duracao: "11:25"
status: transcrita
conteudo_id: 15798
video_id: "14838dd9-ba08-4092-9ae8-9a990ec9c639"
temas: []
---

# Testando método para filtrar pelas regras de autorização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Criando método para filtrar pelas regras de autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a12-criando-metodo-para-filtrar-pelas-regras-de.md) · [Primeiro teste com ABAC na camada de serviços](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a14-primeiro-teste-com-abac-na-camada-de-servicos.md) →

## Transcrição

**[00:00]** Então agora com o nosso novo repositório que vai adicionar o filtro baseado nas habilidades, ou seja, no que o usuário está autorizado a ver, nós vamos fazer um teste nessa aula. Eu quero que vocês entendam muito bem o conceito disso tudo que a gente está fazendo. Então aqui na parte das features, eu vou testar diretamente por aqui, eu adicionei já um curso para que a gente possa fazer a busca usando o repositório direto e claro que tem que ter um curso só para a gente poder ver o resultado então aqui vou criar uma variável para poder pegar o repositório aí eu posso pegar do próprio serviço ou do data source.

**[00:49]** Vou pegar do data source também. Então aqui eu passo a é do tipo course repository, é importante colocar essa tipagem, e eu tenho o if ability. eu tenho o if ability. Então, a primeira coisa que eu vou fazer aqui é criar a habilidade para um usuário. Dentro da fixture nós temos administrador, dois professores e um estudante.

**[01:40]** Então eu vou usar o define ability for passando... Vamos começar pelo admin. Como é que está lá em cima? Ah, ele está só como user, não. Vamos começar pelo admin. Como é que está lá em cima? Ah, ele está só como user, não. Na verdade seria até bom depois mudar para admin. Então vamos passar para cá. Então aqui eu passo a habilidade e eu quero usar um get. Então o que vai acontecer é que ele vai passar todas as informações para cá, mas aqui no action é get com o course. No caso do administrador, eu não tenho nenhum filtro. Então, a gente vai usar aqui o login do type.orm para ver a carry, como que ela está sendo gerada. Então, aqui, se eu quisesse pesquisar, por exemplo, esse curso que acabou de ser criado, que é o curso número 1, eu usaria aqui um where, course.id é igual a 1, passando aqui o valor direto, eu posso usar um get1.

**[02:42]** Então, aqui eu teria o curso, foi encontrado, e o console.log nesse cara. é que ele está chiando, que eu posso ter undefined. Vou fazer o seguinte aqui. Só um teste, então. Vou deixar esse teste expectError e vamos ver o que aconteceu aqui. Ele deu um erro na hora de...

**[03:36]** 73, não há função. Coloquei isso aqui no database, eu já tinha colocado. Ah, eu não posso fazer dessa forma aqui não. Aqui eu tenho que pegar o repositório, se eu pegar ele diretamente do datasource não vai dar certo. estou pegando lá em cima após essa parte ok então aqui é um certo está acontecendo aí depois é que tem a parte de cart que ele acaba criando.

**[04:29]** Vou voltar para cá. Eu fiz o meu getOne, está faltando a wait aqui. Então, aqui está a criação do curso. Onde está o nosso select? Esse from aqui é do teacher. Deixa eu tirar essa parte aqui, que ajuda a gente a olhar melhor. Ele está fazendo o insert, que é essa parte aqui do serviço, que eu também tenho que colocar a wait.

**[05:22]** Esqueci. Pronto. Então nós temos o insert e aqui está o select, ele vai fazer o select de todas as informações do curso e ele não acrescentou nada. E aqui está o curso. Porque o que vai acontecer quando ele fizer a conversão, está vendo esses dois objetos vazios aqui? São dois console logs que estão dentro daquele arquivo que faz a conversão dessa restrição, dessa condição que está aqui, para a carry do banco. O admin não tem nada, então quando chegar nessa parte aqui do roles to carry, aqui ele mostrou o objeto vazio aqui também, não tem nenhuma condição, então não fez transformação nenhuma, dá até para colocar se não tiver condição nenhuma, ele já pode retornar o próprio carry builder que nós iniciamos. Agora vamos mudar o usuário para um professor. Aqui eu posso colocar o Teacher1, que ele acaba devolvendo. Então vamos passar aqui para habilidade. Só verificar uma coisa aqui, eu não sei se o Teacher1 já vai carregar o usuário, é interessante checar.

**[06:47]** Ó, tem aqui o usuário do teacher, beleza, então eu posso passar aqui o teacher1.user. Nós já podemos ver a diferença entre essa consulta com o professor. Essa primeira parte que está sendo mostrada aqui, vamos recapitular, é o primeiro console.log, que é esse aqui, que é justamente quando eu passo a habilidade, a action, o resource, que pode ser um objeto ou um nome ali, pode ser course, pode ser course objeto, enfim, ele vai acabar devolvendo aqui um objeto mais oficial de como tem que ser a busca, sempre com um array colocando todas as restrições. Por exemplo, se eu tiver aqui em permission que o nome do curso também é uma restrição e é a a, aí a gente já vai ver que ele está acrescentando aqui.

**[08:14]** ele está acrescentando aqui, então é como se eu estivesse fazendo um OR, mas aqui é um AND que tem que satisfazer essas duas condições. porque as vezes eu posso repetir aqui um get ele pode pegar o curso que é dele, mas é curso que está publicado, algo assim a gente poderia ter uma restrição de published igual a true, por exemplo então quando eu quero ver se ele está autorizado, são ou um ou outro que ele acaba considerando quando eu tenho essas duas restrições aqui. Mas quando eu faço essa chamada aqui, e aí ela recebe esse role to type urm que é justamente só uma funçãozinha para que a gente possa analisar as condições e pegá-la de forma invertida se a regra é invertida, ou seja, quando eu estou utilizando um cannot, aqui é só para poder fazer a organização porque aí ele retorna negando, então eu tenho aqui a minha condição e depois ele vai fazer a transformação, a gente vê como que acaba ficando, então ele está aqui, a gente pode falar sanitizado, e aí no final das contas, por esse Apply Condition to Carry Builder, ele vai pegar o Carry Builder, aí tem o From, mas está vendo que ele fez o Select aqui já com todas as opções, então tem o From, o Left Join com Teacher,

**[09:58]** aí tem aqui a condição, o Left Join com Usuário, a condiçãoição e depois eu faço a pesquisa do curso. Então isso aqui é muito útil exatamente porque eu posso acrescentar daqui para frente a consulta que eu quiser. Posso acrescentar, na verdade aqui ainda está errado, tem que lembrar de eu tenho que lembrar de fazer aqui endware se eu colocar o early sobre escreve o antigo a gente vai ver agora que ele acrescentou a restrição onde teacher user id, que é o alias que ele deu aqui para a tabela de usuário que ele está fazendo o join, é igual a 2 e aí ele concatenou aqui, então eu posso concatenar qualquer tipo de consulta.

**[10:47]** Isso faz justamente o que a gente estava falando de não ter que ficar refatorando quando tiver novos usuários ou coisas assim. Imagina você ter que ficar repassando em todos os serviços para poder fazer mudanças, porque você fez apenas mudança aqui nas regras. Esse é o ponto que a gente está fazendo para não ter que fazer isso. Então a gente consegue fazer qualquer tipo de consulta. Agora nós vamos terminar o processo organizando a construção desse ability, passando para o serviço e criando a nossa autorização.

---

← [Criando método para filtrar pelas regras de autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a12-criando-metodo-para-filtrar-pelas-regras-de.md) · [Primeiro teste com ABAC na camada de serviços](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a14-primeiro-teste-com-abac-na-camada-de-servicos.md) →
