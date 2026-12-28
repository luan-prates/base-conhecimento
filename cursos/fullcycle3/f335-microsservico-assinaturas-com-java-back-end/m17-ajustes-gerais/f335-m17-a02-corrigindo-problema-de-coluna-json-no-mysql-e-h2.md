---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Ajustes Gerais"
aula: 2
titulo: "Corrigindo problema de coluna json no mysql e h2"
duracao: "07:57"
status: transcrita
conteudo_id: 13436
video_id: "564aff08-e6ad-47ba-8242-06f7458f8af3"
temas: []
---

# Corrigindo problema de coluna json no mysql e h2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Ajustes Gerais](f335-m17-ajustes-gerais.md)

← [Mapenado accountId para o keycloak no signup](../m17-ajustes-gerais/f335-m17-a01-mapenado-accountid-para-o-keycloak-no-signup.md) · [Métodos helper para leitura de valores do resultset](../m17-ajustes-gerais/f335-m17-a03-metodos-helper-para-leitura-de-valores-do.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bom, na aula de hoje a gente vai corrigir um problema que eu peguei durante os testes de regressão que tem uma divergência entre a forma como o H2 e o MySQL interpretam o tipo de campo JSON, tá? e a gente vai fazer um fix que vai fazer funcionar para esses dois caras, né? considera um pouquinho o workaround, né, para não ser gambiarra, mas eu estava analisando outras bibliotecas pelo GitHub e eles fazem algo muito próximo, muito parecido então qual é o problema e o que a gente vai fazer? O principal problema é na tabela de eventos, que a gente está usando aqui, event data do tipo JSON, tá?

**[00:58]** e o H2 interpreta esse cara de uma maneira e o MySQL interpreta de outra maneira, então quando a gente vai lá no nosso repositório aqui de eventos a gente está persistindo esse cara, event data, como binário e o MySQL não deixa armazenar como binário e o H2 deixa, esse é o problema então o que a gente tem que fazer? A gente tem que converter ele para string, tá? a gente vai passar string para o nosso querido como valor desse cara e aqui a gente vai obter como string também e aí o que isso implica? Isso implica principalmente, cadê? Aqui, na hora de serializar, aqui, a gente não vai trabalhar mais com binário, vai trabalhar com tipo string e aí lá em cima a gente tem que usar o writeValue as string também o problema está aqui, na hora de desserializar, quando a gente recebe o evento que veio do banco de dados, para converter para um domem event que a gente pega aquele event type e converte aqui, esse cara ele volta do MySQL, ou melhor, no H2, que é onde tem o problema quando a gente muda para string ele volta como string de string, no MySQL ele volta certo, mas no H2 ele volta como uma string, tipo archar dentro de uma string e aí a gente tem um problema, então o que a gente tem que fazer? A gente vai ter que usar um outro método chamado readTree

**[02:39]** que esse cara não existe, a gente vai ter que criar, então vamos lá, vamos criar ele é basicamente, vou copiar esse cara aqui e vou chamar ele de readTree, ele recebe um JSON e ele recebe, a gente tem que se educar, a gente vai receber uma class direto e aí o que a gente vai fazer aqui? A gente vai precisar ter uma logiquinha aqui, que é o seguinte a gente vai chamar instance.mapper.readTree.readTree e esse cara, na verdade ele não recebe uma class, ele recebe só o JSON e aí se for do tipo textNode, a gente vai dar um return chamando ele mesmo, chamando readTree de novo, ele fica num loop até tirar o textNode, tirar o textNode, até chegar no JSON correto, do contrário, return instance.mapper.convertValueValEclass tá bom, vou até colocar um breakpoint aqui, porque ao executar os testes, a gente vai ver como que ele fica, vou dar como debug para mostrar para vocês, para vocês conseguirem visualizar direitinho o que acontece

**[04:23]** vou tirar todos os breakpoints aqui então, o que ele vê de JSON? Tá vendo que ele tá vindo uma string dentro de uma string? é isso que eu tô falando para vocês, que quando muda de binário para text, o h2 ele não entende, e isso ele armazena, faz essa cagada aqui de colocar string dentro de string e aí quando a gente chama esse readTree, ele volta um textNode, e aí justamente é o que a gente tá verificando, então se for textNode, ele cai aqui de novo não passa o próprio JSON, ele passa o val.ftxt, e é aí que a gente vai fazendo o unwrap, ou seja, desdobra, desdobra, desdobra, até chegar no JSON mesmo e não no JSON da string, não a string de JSON, e isso aqui é bastante importante, se passar o JSON igual eu fiz ali, vai ficar num loop infinito então, vai cair aqui de novo, vai ver que é textNode, e vai voltar pra cá, aí ele voltou pra cá, olha como é que tá agora, já fez um unwrap, tá vendo?

**[05:54]** então ele vai converter, e agora ele já é um objectNode, agora sim ele conseguiu converter para um objeto, e a gente pega esse objeto e converte pra classe que a gente quer e aí se voltar lá, ele vai passar corretamente, então o teste já passou, e funcionou bacana, então o problema é corrigido agora, se a gente rodar a nossa aplicação de novo, vou até rodar no modo debug aqui, e vou voltar com o nosso breakpoint aqui se bem que acho que a gente não vai conseguir ver funcionando esse cara no MySQL, porque a gente não faz o unmarshall dele, eu acho mas se a gente tentar persistir, agora lembra que a gente tentou fazer o signup, tá dando um problema por conta da forma como inseria o dado no MySQL pra esses eventos, então agora se a gente colocar aqui, beleza, vou executar esse cara, caiu até aqui no event repository, vou dar F9 e agora ele criou com sucesso, porque a gente corrigiu aquele problema que tava acontecendo, que é o MySQL não entende coluna JSON passando um binário ele espera que a gente passe de fato uma string representando o JSON, então esse nosso id aqui, se a gente for lá no banco, agora a gente tem esse nosso novo usuário aqui, e até temos também o evento de usuário criado, do usuário criado aqui já funcionando, vou colocar uma barra aqui sem querer

**[07:35]** e salvo aqui as informações, bacana, então com isso a gente resolve esse problema que funciona tanto pro H2 quanto pro MySQL, e espero que funcione pra todos os outros problemas que a gente tem aí, show de bola, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Mapenado accountId para o keycloak no signup](../m17-ajustes-gerais/f335-m17-a01-mapenado-accountid-para-o-keycloak-no-signup.md) · [Métodos helper para leitura de valores do resultset](../m17-ajustes-gerais/f335-m17-a03-metodos-helper-para-leitura-de-valores-do.md) →
