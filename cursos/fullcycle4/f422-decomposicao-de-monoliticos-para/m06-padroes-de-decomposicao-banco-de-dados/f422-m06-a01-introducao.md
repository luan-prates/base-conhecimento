---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Padrões de Decomposição - Banco de dados"
aula: 1
titulo: "Introdução"
duracao: "04:31"
status: transcrita
conteudo_id: 17042
video_id: "63e47441-99c1-4128-8a9e-9431c4459b1f"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Padrões de Decomposição - Banco de dados](f422-m06-padroes-de-decomposicao-banco-de-dados.md)

← [CDC na prática](../m05-padroes-de-decomposicao-aplicacao/f422-m05-a09-cdc-na-pratica.md) · [Database View](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a02-database-view.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós já falamos sobre vários padrões que nos auxiliam a decompor o nosso monolito em vários microserviços, nós falaremos sobre a decomposição do banco de dados. Que agora nós vimos a decomposição a nível de aplicação, porém os dados também idealmente devem ser decompostos, tá? Mas por que? É um problema de fato nós termos um banco de dados compartilhado? E sim, na maioria das vezes é sim o problema. Porque nós não conseguimos escolher o que nós vamos compartilhar e o que nós vamos esconder. Então, ao ter um banco de dados compartilhado, nós meio que perdemos a autonomia sobre as informações. Afinal de contas, vários serviços, várias pessoas utilizam aquelas informações, aquelas tabelas, precisam acessar aqueles dados e nós não podemos esconder uma parte dos dados, modificar, alterar, enfim, nós precisamos deixar ali tudo exposto. É claro que utilizando permissões talvez a gente consiga resolver algum problema ou outro, porém essa abordagem tem aí uma série de limitações, tá?

**[00:58]** Além disso, nós não temos a liberdade de alterar o esquema se necessário. Então, se nós precisarmos de alterar a estrutura das tabelas, nós não conseguimos, porque existem outras aplicações acessando aquelas tabelas naquela estrutura. Bom, se nós precisarmos de fato alterar, nós precisamos que todas aquelas outras aplicações se ajustem àquele novo esquema, o que vai ser bem trabalhoso. Além disso, nós não sabemos quem controla os dados. Então, quando diferentes serviços se escrevem no banco de dados, ou seja, nas mesmas tabelas, nós vamos ter uma baixa coesão das funcionalidades de negócios. Nós não sabemos, de fato, quem é responsável por aquelas informações. Afinal de contas, aquelas informações são alteradas por diferentes serviços. E aí, se eu tenho um determinado problema, se eu preciso encontrar um bug, já é um problema gigantesco, né? Porque eu tenho que identificar ou eu tenho que analisar uma série de aplicações e isso é um problema da baixa coesão. São vários serviços, vários lugares alterando aquele mesmo conjunto de dados, tá?

**[02:03]** Então, esses daqui são alguns dos problemas. Só para que você tenha noção de que realmente ter um banco de dados compartilhado, na maioria das vezes, não é uma boa ideia. O ideal é que a sua equipe cuide daquele microserviço e cuide também dos dados que aquele microserviço manipula, tá? O ideal é que os dados sejam acessíveis através de um serviço, através de alguns endpoints e não através do acesso direto ao banco de dados. É claro que isso pode levar você a várias inconsistências, a vários problemas com as informações. Alguém pode excluir alguma informação que não deveria excluir, alterar alguma informação que não deveria alterar. Enfim, além dos problemas de segurança, nós temos esses outros problemas aqui que eu listei. Bom, existem algumas exceções, mas são realmente exceções. Existem alguns dados que são somente leitura, são estáticos, não se alteram. Você poderia imaginar ali uma tabela que guarda as informações de países e junto com essas informações de países também a moeda de cada um desses países.

**[03:05]** É algo que não vai ser alterado muito provavelmente. Se for alterado, quem vai alterar vai ser uma pessoa ali da parte administrativa, vai ser executado por uma tarefa administrativa e não de fato pelo que é o core do seu negócio, por um usuário final, enfim. São dados que, nesse caso, talvez faça sentido, tá? Talvez faça sentido você ter um banco compartilhado para ter esses dados de somente leitura, esses dados estáticos que não são alterados geralmente por serviços. Bom, nós temos também o caso aqui do database as a service, que é quando algum serviço, algum produto precisa simplesmente acessar algumas informações novamente somente como leitura, tá? Ao invés de acessar um endpoint HTTP, ele precisa de acessar essas informações através de um banco de dados. Bom, existe na verdade um padrão Com esse nome, Database as a Service, nós falaremos sobre esse padrão com mais detalhes um pouco mais adiante, mas essas daqui são duas exceções, talvez existam mais, mas eu acho que a gente pode se ater a essas duas exceções aqui. Porém, via de regra, nós não queremos bancos de dados compartilhados. Cada microserviço acessa o seu próprio banco de dados e somente a esse banco de dados e não outros bancos de dados.

---

← [CDC na prática](../m05-padroes-de-decomposicao-aplicacao/f422-m05-a09-cdc-na-pratica.md) · [Database View](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a02-database-view.md) →
