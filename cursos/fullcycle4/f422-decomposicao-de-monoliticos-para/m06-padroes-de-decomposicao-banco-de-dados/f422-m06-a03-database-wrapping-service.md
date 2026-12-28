---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Padrões de Decomposição - Banco de dados"
aula: 3
titulo: "Database Wrapping Service"
duracao: "03:28"
status: transcrita
conteudo_id: 17044
video_id: "9e80500c-f2ab-4f4a-99bd-0d1d3feb96c5"
temas: []
---

# Database Wrapping Service

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Padrões de Decomposição - Banco de dados](f422-m06-padroes-de-decomposicao-banco-de-dados.md)

← [Database View](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a02-database-view.md) · [Aggregate Exposing Monolith](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a04-aggregate-exposing-monolith.md) →

## Transcrição

**[00:00]** Bom, pessoal, nós falaremos agora do padrão Database Wrapping Service, que se nós traduzirmos aí seria basicamente serviço encapsulador de banco de dados, onde a ideia é exatamente essa que o próprio nome sugere, né? É nós encapsularmos o banco de dados em um serviço para que as pessoas agora não acessem mais diretamente o banco de dados, mas sim acessem o serviço. Pode ser uma API REST que oferece as operações de CRUD básicas, para as tabelas daquele banco de dados, porque a ideia aqui é que seja um serviço bem simples, seja um encapsulador sem muita lógica de negócios, tá? Então são validações simples e ele já vai lá e repassa as informações para o banco de dados, seja um insert, seja um update, seja um delete, seja uma operação de leitura, tá? E bom, qual que é a ideia? A ideia, o principal objetivo nosso é impedir que os outros times, as outras pessoas, os outros produtos que eles parem de adicionar dados, adicionar procedures, tabelas, funções, triggers no banco de dados. Nós não queremos que esse banco de dados continue crescendo, porque não sei se vocês já tiveram essa experiência, já trabalharam em alguma empresa onde tem um banco de dados e todo mundo acessa aquele banco de dados. Aquele banco de dados, ele possui procedures, ele possui várias triggers, Ele possui várias views, várias funções, que são, na verdade, essenciais para o negócio, mas todo mundo tem acesso àquilo, todo mundo altera, vira aquela bagunça, ninguém é responsável por nada. Mas a gente não consegue se livrar daquele banco de dados, tá? As tabelas não possuem nenhum padrão de nomenclatura, porque, afinal de contas, várias equipes criam as tabelas, as views, seguindo o seu próprio padrão, as suas próprias convenções.

**[01:40]** E a ideia é nós impedirmos que esse problema aumente. Nós não vamos conseguir, claro, num primeiro momento pensar em decomposição, pensar em microserviços, porque o nosso problema é muito maior. Então, o nosso primeiro passo, ele é impedir que essas pessoas continuem acessando esse banco de dados. Então nós vamos chegar num ponto em que nós vamos falar para todas as equipes pararem de acessar diretamente os bancos de dados, começarem a alterar os seus serviços para agora acessarem esse encapsulador, esse novo serviço, tá? Uma vez que todo mundo já tenha feito isso, já tenha alterado, as suas aplicações, aí sim a gente tem liberdade, a gente volta a ter controle sobre o banco de dados e com o tempo a gente começa a ter a possibilidade de extrair as lógicas de negócio que estão nas procedures para a aplicação. Eventualmente nós conseguimos também começar a decompor esse banco de dados, que é o nosso objetivo final.

**[02:37]** Bom, tem a vantagem de permitir a escrita e aplicar lógicas mais complexas em relação ao padrão que nós vimos na aula anterior. Na aula anterior nós vimos somente a ideia de criar views, agora nós temos algo que é muito mais flexível. Nós conseguimos aplicar lógicas de negócio, nós conseguimos nós permitimos agora também a escrita, mas é claro que nós temos a desvantagem de exigir mudanças do lado do consumidor. Agora, todo mundo, todos os times que estão acessando aquele banco de dados precisam alterar as suas aplicações para utilizarem provavelmente uma API REST ou algo do tipo. Então, novamente, esse daqui é um padrão paliativo, assim como o padrão anterior. Nós precisamos pelo menos ter controle sobre o banco de dados para que a gente comece a pensar em decomposição e esse padrão aqui com certeza nos ajudará com isso.

---

← [Database View](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a02-database-view.md) · [Aggregate Exposing Monolith](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a04-aggregate-exposing-monolith.md) →
