---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Lock pessimista e otimista"
aula: 2
titulo: "Identificando race conditions"
duracao: "05:52"
status: transcrita
conteudo_id: 17841
video_id: "bfccffd5-4545-4411-bbfb-88e737c264c7"
temas: []
---

# Identificando race conditions

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Lock pessimista e otimista](f420-m04-lock-pessimista-e-otimista.md)

← [Introdução](../m04-lock-pessimista-e-otimista/f420-m04-a01-introducao.md) · [Lock pessimista](../m04-lock-pessimista-e-otimista/f420-m04-a03-lock-pessimista.md) →

## Transcrição

**[00:00]** Pessoal, para nós sabermos quando utilizar um lock, seja otimista ou pessimista, nós primeiro precisamos saber se aquele processo está sujeito a um race condition. Uma race condition vai acontecer quando nós temos vários usuários ou processos que estão concorrendo, que estão disputando pelo mesmo recurso. E aí nós precisamos controlar quem tem acesso àquele recurso. quem não tem acesso àquele recurso. E nós temos um problema de race condition aqui dentro desse use case. E bom, é até bastante óbvio, tá? Quando nós vamos fazer uma reserva, nós precisamos primeiro verificar se existe disponibilidade daquele quarto para aquele período. Então é por isso que nós consultamos aqui a tabela de disponibilidade de quartos, enviando, claro, o ID do hotel, o tipo do quarto e o período, e nós verificamos se nós temos disponibilidade para aquele período que o usuário está solicitando e para aquela quantidade de quartos.

**[00:54]** Se não há disponibilidade, eu lanço uma exceção e interrompo o fluxo. Agora, se há disponibilidade, pelo menos nesse momento aqui, nós continuamos o fluxo. Nós calculamos o valor total da reserva, nós criamos uma instância de reservation, salvamos um banco de dados, então atualizamos a disponibilidade desses quartos. Agora, o problema vai acontecer quando nós temos vários usuários tentando reservar o mesmo tipo de quarto, uma mesma data, no mesmo período. Por quê? Se nós temos ali várias requisições simultâneas, basicamente executando ao mesmo tempo, vamos supor que nós tenhamos aqui um único quarto disponível, tá? E eu tenho cinco requisições solicitando uma reserva para aquele mesmo quarto, para aquele mesmo tipo de quarto, no mesmo período. Bom, no momento em que essas cinco requisições fizerem a consulta de disponibilidade, eles vão verificar que é a disponibilidade. Por quê?

**[01:50]** Porque nenhuma reserva ainda foi concluída. Ainda existe aquele quarto disponível. Porém, todas essas cinco requisições vão executar. A primeira vai conseguir fazer a reserva, vai atualizar aqui a tabela de disponibilidade de quartos e vai comitar. Porém, a segunda vai fazer a mesma coisa, tá? Porque não existe nenhum outro bloqueio. A segunda requisição não sabe que depois que ela verificou a disponibilidade, aquele quarto já foi reservado. Nesse intervalo dela verificar a disponibilidade e fazer o commit, já houve uma reserva. Então, nós temos vários usuários que estão competindo por aquele recurso, competindo pelo quarto, e nós vamos precisar de um mecanismo para evitar esse problema. Bom, eu criei aqui um caso de teste, é muito importante nós termos um teste para isso, para verificar se a nossa abordagem está funcionando ou não, onde nós simulamos esse cenário.

**[02:46]** quatro requisições simultâneas, concorrentes. Parece um caso de teste complexo, é relativamente complexo, comparados os outros aqui, Porém, eu acho que nós conseguimos entender aqui com facilidade. Nós estamos fazendo o seguinte, nós vamos criar uma disponibilidade para um quarto, de um único quarto, Então, nós vamos salvar na tabela de disponibilidade que existe somente um quarto disponível. E aí, nós vamos... Salvar isso daqui, nessa tabela aqui de disponibilidade, e também salvar um valor qualquer para esses quartos. Nós vamos criar aqui um input com as mesmas informações, os mesmos parâmetros, no mesmo período, e nós vamos criar cinco requisições enviando esse mesmo input.

**[03:36]** Ou seja, somente a primeira requisição deve ser bem-sucedida, ou somente uma das requisições deve ser bem-sucedida. As outras três requisições devem falhar, certo? Então, para isso, eu utilizo aqui um mecanismo do .NET. Então, eu faço o schedule, que nós chamamos de uma task. Que será depois o agendamento de uma task aqui pelo sistema operacional, que vai obter uma thread do pool de threads e vai executar essa task de forma assíncrona. Mas, para garantir que elas serão executadas de forma paralela, cada uma dessas tasks, eu crio aqui um objeto do tipo barrier. Então, com esse objeto aqui, eu consigo esperar para que todas as threads, todas as tasks, elas cheguem nesse mesmo ponto e, depois que elas chegarem no mesmo ponto, elas vão chamar o nosso POST como JSON.

**[04:29]** Para que eu tenha o máximo de paralelismo aqui possível. Depois de nós, então, executarmos todas essas tasks, nós vamos verificar o seguinte: Quantas foram bem-sucedidas e quantas falharam. E eu preciso que apenas uma tenha sido bem-sucedida. Se nós tivermos mais de uma bem-sucedida, então, eu tenho uma exceção. E aí, nós vamos falhar esse teste. E depois, eu faço as outras verificações também. Verifico se, de fato, há uma única reserva criada no banco de dados, se a disponibilidade dos quartos foi atualizada corretamente, para nós garantirmos que, de fato, tudo deu certo. Então, basicamente, é isso, nós disparamos quatro requisições paralelas e verificamos se somente uma delas foi bem-sucedida. Então, vamos lá, deixa eu executar aqui os testes, deixa eu colocar para executar somente esse teste aqui.

**[05:23]** Bom, pessoal, o teste foi executado, como vocês podem observar, nós temos uma falha aqui, por quê? Porque nós temos que todas as quatro requisições, elas foram bem-sucedidas, nós recebemos 201 em todas as quatro, ou seja, nós criamos quatro reservas, sendo que nós tínhamos somente um quarto disponível. Então, mesmo tendo aqui o Unit of Work rodando tudo dentro de uma mesma transação, nós não temos a garantia de que não haverá problemas de Race Condition.

---

← [Introdução](../m04-lock-pessimista-e-otimista/f420-m04-a01-introducao.md) · [Lock pessimista](../m04-lock-pessimista-e-otimista/f420-m04-a03-lock-pessimista.md) →
