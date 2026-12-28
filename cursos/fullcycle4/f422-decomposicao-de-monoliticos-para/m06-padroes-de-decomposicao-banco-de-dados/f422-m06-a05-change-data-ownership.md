---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Padrões de Decomposição - Banco de dados"
aula: 5
titulo: "Change Data Ownership"
duracao: "04:42"
status: transcrita
conteudo_id: 17046
video_id: "a8ee9422-f11b-438f-aad6-5a49a722a0ba"
temas: []
---

# Change Data Ownership

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Padrões de Decomposição - Banco de dados](f422-m06-padroes-de-decomposicao-banco-de-dados.md)

← [Aggregate Exposing Monolith](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a04-aggregate-exposing-monolith.md) · [Sincronizar os dados pela aplicação](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a06-sincronizar-os-dados-pela-aplicacao.md) →

## Transcrição

**[00:00]** Pessoal, nós acabamos de ver então que quando nós criamos um novo microserviço, e esse microserviço ainda precisa de acessar informações que são gerenciadas pelo monolito, precisa acessar informações de agregados que estão persistidos dentro do banco de dados do monolito, essa comunicação se dá através de uma API, através de um serviço, e não através de acesso direto ao banco de dados. Beleza. Mas o que acontece quando o sentido da comunicação é inverso, quando o monolito precisa acessar informações que agora são gerenciadas pelo novo microserviço. Bom, aí nós temos o padrão Change Data Ownership, que é a transferência da responsabilidade dos dados, a transferência da posse dos dados. Bom, Esses dois padrões são muito semelhantes, como eu já disse, a diferença é simplesmente o sentido da comunicação. Agora nós estamos falando do monolito acessando esse novo microserviço, porém aqui tem um ponto que torna esse padrão bem mais complexo. Até agora nós vimos padrões relativamente simples, então são bem tranquilos de serem implementados, porém agora nós temos uma transferência de dados. Agora nós temos um novo microserviço que gerencia seus próprios agregados e, portanto, esses agregados precisam ser persistidos em um novo banco de dados. No exemplo anterior, nós vimos um microserviço fictício, esse microserviço de tarifas, que não persiste informações, que não gerencia estado, o que é algo bem raro, ele simplesmente faz cálculos, então foi tranquilo. Agora, nós estamos falando de um microserviço como, por exemplo, um microserviço de catálogo, que precisa gerenciar informações dos quartos, gerenciar informações dos hotéis em si, dos tipos de quartos e assim por diante. Então ele precisa de um mecanismo de persistência, portanto ele precisa do seu próprio banco de dados, já que ele não pode acessar aquele banco de dados antigo mais. Ele precisa do seu próprio banco de dados, tá?

**[01:59]** A complexidade aqui se dá em como nós vamos pegar as informações que estão naquele monolito e transferir agora para um novo banco de dados. E qual que é a complexidade, né? A questão é que se nós tivermos algum problema, nós queremos dar o rollback fácil. Nós queremos voltar para o que era antes para que a gente tenha tempo de corrigir o problema. Igual nós fizemos, por exemplo, quando nós trabalhamos com padrão estrangulador. O interessante do padrão estrangulador que nós vimos na sessão anterior é que ele permite que a gente faça a virada de chave de uma forma bem tranquila. E se acontecer algum problema, a gente volta para o monolito. Se a gente tem um problema no microserviço, a gente volta facilmente para o monolito sem muito esforço. Agora, a gente precisava de algo um pouco semelhante aqui. Mas como a gente vai fazer isso? Se a gente tiver algum problema, nesse microserviço que envolve transferência de dados, a gente precisa de voltar a gerenciar os dados utilizando o banco de dados monolito. Então, essa transferência, essa parte de migração de dados já é um desafio à parte que envolve outros padrões sobre os quais nós falaremos um pouco mais adiante.

**[03:12]** Bom, só para fixar, então, a ideia aqui desse padrão, eu trouxe dois diagramas para que a gente entenda um pouco melhor. Nós temos o Monolith e temos o microserviço de catálogo. Vamos considerar que, num primeiro momento, eles estão acessando o mesmo banco de dados, somente para nós testarmos, para nós verificarmos se as lógicas de negócio aqui estão ok, somente de uma forma temporária. Mas agora a gente quer fazer a migração. Agora cada um, cada serviço vai gerenciar os seus próprios dados. Nosso objetivo, então, é esse. É que o Monolitho acesse o seu próprio banco de dados. Aqui nós já não teremos mais informações do catálogo, nós já não teremos mais informações do quarto, dos hotéis e do chip de quartos. A gente pode até ter essas informações, mas elas precisam ser replicadas do banco de dados específico do catálogo, tá? Se nós tivermos essas informações, elas não são gerenciadas pelo monolito, mas elas vêm no microserviço de catálogo. Aqui do lado direito nós temos, de fato, o microserviço do catálogo com o seu próprio banco de dados aqui com as tabelas, de fato, do catálogo.

**[04:15]** Agora, se o monolito em algum momento precisa acessar essas informações, ele pode acessar essas informações via serviço. Mas nunca acessando diretamente esse banco de dados, tá? Acessando diretamente o banco de dados catálogo. Então, essa daqui é a ideia. Nas próximas aulas falaremos aí sobre como nós vamos trabalhar na sincronização das informações, na transferência de dados entre esses bancos de dados.

---

← [Aggregate Exposing Monolith](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a04-aggregate-exposing-monolith.md) · [Sincronizar os dados pela aplicação](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a06-sincronizar-os-dados-pela-aplicacao.md) →
