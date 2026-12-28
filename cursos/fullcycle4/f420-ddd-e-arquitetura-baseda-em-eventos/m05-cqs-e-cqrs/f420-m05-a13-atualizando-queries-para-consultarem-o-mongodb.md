---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 13
titulo: "Atualizando Queries para consultarem o MongoDB"
duracao: "07:24"
status: transcrita
conteudo_id: 17857
video_id: "2aa858fd-9903-435a-a259-9496bf45d752"
temas: []
---

# Atualizando Queries para consultarem o MongoDB

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Teste Manual](../m05-cqs-e-cqrs/f420-m05-a12-teste-manual.md) · [Enriquecimento de eventos](../m05-cqs-e-cqrs/f420-m05-a14-enriquecimento-de-eventos.md) →

## Transcrição

**[00:00]** Agora nós iremos refatorar as queries para consultar os dados no banco de dados de leitura e não de escrita. Temos somente duas queries, getReservation e listReservations. Então vamos lá. Aqui no nosso handler nós podemos acessar o reservation dao, que por enquanto acessa o Postgres. Então precisamos trabalhar aqui. Antes disso... Vamos fazer aqui alguns ajustes. Nós vamos acessar aqui o projeto de consumers e nós iremos copiar esses dois packages para dentro de Deira, porque agora nós precisamos desses packages aqui dentro. Nós precisamos do Mongo e vamos precisar também dessas configurações. Bom, concorda comigo que aqui dentro... de Consumers, nós temos esses Models, porém, esse Reservation Model, ele será necessário também aqui dentro do meu Infradireta, para que eu consiga acessar as informações do Mongo.

**[00:59]** Então, eu poderia mover aqui o Reservation Model para dentro de Infradireta e depois referenciar esse projeto aqui dentro, ou então eu posso só copiar e é isso que eu vou fazer. Então, aqui dentro do meu projeto Infradireta, eu vou criar aqui uma pasta Models, e eu vou criar a classe ReservationModel e eu vou simplesmente fazer uma cópia. Então, vamos pegar aqui tudo o que está em ReservationModel, copiar e perfeito. Essa daqui é a nossa representação dos documentos dentro dessa collection. Agora nós de fato conseguimos trabalhar aqui dentro de ReservationDAO. A primeira coisa que nós faremos é receber aqui o nosso Mongo Database.

**[01:47]** Então nós teremos aqui essa referência, não teremos mais a nossa conexão com o Postgres, não precisamos mais dela. E aqui observe que nós estamos filtrando pelo Hash ID e ordenando por data de criação. Faremos a mesma coisa então aqui no Mongo. Deixa eu só criar aqui esse campo, esse field, region, reservations, que representa a nossa collection. Para nós então filtrarmos... por guest ID e depois ordenarmos, nós vamos utilizar aqui esse filter e o sort, simples assim. E agora nós iremos fazer a nossa query de fato, então nós chamamos aqui reservations, find passando o nosso filter, sort passando o sort e fazemos um toList para de fato executar a query, não precisamos mais desse SQL aqui.

**[02:41]** Não precisamos desse Results. E agora nós precisamos mapear o nosso Reservation Model para ReservationResult, igual nós fazíamos aqui anteriormente. Então, aqui dentro de ReservationModel, para o nosso código ficar um pouquinho mais legível, eu vou criar aqui um método auxiliar que faz esse mapeamento. Então, aqui dentro teremos o ReservationResult. Então, aqui em ReservationDAO, basta que a gente faça aqui o ajuste. para DTO de ReservationResult. Aqui na verdade seria melhor nós chamarmos de Model, estamos chamando de Model aqui dentro desse projeto. Então, o nosso primeiro método já foi finalizado. O segundo é muito similar. A única diferença aqui é que nós estamos buscando o único registro pelo ID, até por isso não faz sentido nós ordenarmos, porque nós teremos somente um único documento, então eu vou só copiar aqui e colar para que vocês vejam o código. que é muito simples.

**[03:38]** Temos um filtro aqui, agora para o reservation ID, passamos no find, chamamos o first or default, que vai retornar nulo caso esse documento não seja encontrado, e aqui nós fazemos um mapeamento chamando aquela função ou aquele método auxiliar. Agora não precisamos mais desse DTO aqui. Então, nós já temos aqui o nosso reservation now funcionando corretamente, ou esperamos que esteja funcionando, tá? Na verdade, nós precisamos ainda de fazer algumas alterações, porque nós vamos precisar registrar aqui o nosso client, idealmente dentro dessa infraestrutura, tá? Porque faz mais sentido nós colocarmos ele aqui dentro de infraestrutura do que dentro de consumers. Então, eu vou criar aqui um novo método dentro de Service Collection Extensions, na verdade, aqui dentro de infraestrutura, tá?

**[04:34]** Teremos aqui um Edge Reservations MongoDB. Então, deixa eu pegar aqui o código. Beleza. Nós teremos aqui este novo método e nós vamos copiar do projeto de Consumers toda essa parte. Essa parte aqui nós iremos copiar, ok. Vamos colar aqui dentro. E o nosso MongoDB Settings, agora ele precisa ser copiado também. Então, eu vou inclusive copiar toda a pasta Configuration, tá? Configuration aqui pra dentro. Beleza. Deixa eu fazer aqui o import. Agora sim, eu vou só fazer aqui o ajuste das namespaces, tá? Então, como eu copiei o mongo -series, ele veio com a namespace do outro projeto. Vamos verificar se tem algum erro.

**[05:22]** Ah, sim, eu preciso dar um return services. Perfeito. Aqui em Service Collection Extensions, fala que tem um erro porque nós já não temos mais essa namespace. Então, ok. Não precisamos mais de configuration aqui dentro. Então, aqui na configuração dos nossos serviços, nós estamos somente configurando os dois ReadStore. Não precisamos configurar o Mongo, configurar o client do Mongo, porque nós já fazemos isso dentro do projeto de infraestrutura aqui dentro de Service Collection Extensions. Eu acho que faz mais sentido nós termos essa configuração aqui dentro. Bom, agora nós precisamos chamar esse método aqui dentro do nosso programa. Então, deixa eu verificar aqui em source, ok, program, nós não precisamos mais desse builder configuration aqui, mas nós vamos precisar adicionar reservations mongodb, opa, pad, reservation mongodb, ok, passando aqui builder configuration, e agora sim.

**[06:21]** Agora eu acho que nós já temos aqui tudo corretamente registrado e supostamente funcionando. Então nós vamos executar o nosso projeto. Eu já coloquei aqui os containers para rodarem. Beleza, Ele já abriu aqui o Swagger para mim. Agora nós vamos listar as reservas. Para listar as reservas nós precisamos informar pelo menos aqui um guest ID. Então deixa eu pegar aqui aquele ID de hóspede que nós criamos para os testes. Vamos executar e perfeito. Temos aqui já um 200 com a nossa reserva. Agora nós vamos obter aqui esse ID, da única reserva que nós temos, e vamos fazer uma consulta pelo ID para verificar se está funcionando. E está funcionando perfeitamente, Agora sim. Agora todos os nossos comandos, eles persistem informações no Postgres, e eles leem também informações do Postgres, eles precisam carregar as entidades já existentes a partir do Postgres.

**[07:18]** Enquanto as nossas queries acessam somente o MongoDB.

---

← [Teste Manual](../m05-cqs-e-cqrs/f420-m05-a12-teste-manual.md) · [Enriquecimento de eventos](../m05-cqs-e-cqrs/f420-m05-a14-enriquecimento-de-eventos.md) →
