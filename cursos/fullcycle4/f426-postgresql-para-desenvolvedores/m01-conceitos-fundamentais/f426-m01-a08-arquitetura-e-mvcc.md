---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 8
titulo: "Arquitetura e MVCC"
duracao: "08:29"
status: transcrita
conteudo_id: 18688
video_id: "e06a2253-82e2-4ca8-884e-16102ae2b099"
temas: []
---

# Arquitetura e MVCC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Conceitos fundamentais 5](../m01-conceitos-fundamentais/f426-m01-a07-conceitos-fundamentais-5.md) · [Detalhando MVCC](../m01-conceitos-fundamentais/f426-m01-a09-detalhando-mvcc.md) →

## Transcrição

**[00:00]** Bom gente, vamos começar aqui então nossa primeira aula do primeiro módulo do nosso curso de Postgres, tá? Nessa primeira aula a gente vai falar um pouquinho da arquitetura interna de como o Postgres funciona, tá? Pra gente escrever um código ser eficiente, a gente precisa entender conceitos de desenvolvimento. Acho que aqui é o mesmo cenário, né? Pra gente conseguir usar melhor uma ferramenta... a gente precisa conhecer alguns conceitos, entender um pouco como ela funciona. Não adianta só sair usando, certo? A primeira coisa que eu quero falar é que o Postgres é um pouquinho diferente de outros bancos de dados. Ele usa uma arquitetura que a gente chama de multiprocesso.

**[00:48]** Ela é diferente dos outros bancos que geralmente utilizam uma arquitetura multithread, certo? O que quer dizer uma arquitetura multiprocesso? Eu vou passar por alguns processos aqui que o Postgres utiliza internamente para gerenciar diversos recursos que ele possui e o funcionamento dele durante a sua execução. Certo? Então vamos lá. Vamos começar pelo principal aqui, que é o Postmaster. O Postmaster é o processo pai do Postgres. Ele é o único processo que está ativamente escutando a porta de entrada do banco de dados. Quando a sua aplicação tenta se conectar, quando ela se conecta ao Postgres, é esse processo que vai recepcionar essa conexão.

**[01:43]** Quando ele recebe isso, quando a sua aplicação se conecta... O Postmaster faz um fork, ele cria um novo processo, que é um processo que a gente chama de Backend Process. Pensa assim, deixa eu dar um exemplo um pouco mais do dia a dia aqui, do que é o Postmaster e o Backend Process. Pensa no restaurante. O restaurante é uma boa. Pensa no restaurante. O Postmaster é aquela pessoa que te recebe na entrada do restaurante, que te leva até a sua mesa. Certo? E o Backend Process vai ser o garçom que vai atender a sua mesa. Mas pensa que ele é um garçom dedicado para a sua mesa. Ele não atende nenhuma outra mesa do restaurante.

**[02:30]** Então, se você tem 100 mesas, você vai ter 100 garçons dedicados. Isso garante um atendimento exclusivo, isolado, aquele garçom é só para sua mesa, ele não vai estar dividindo atenção com ninguém. Mas, vamos lá, de volta aqui para o nosso mundo. Isso vai consumir mais recursos, certo? Vai consumir mais memória, mais CPU por conexão. E aí isso implica que a gente tem que ter uma atenção muito grande ao pooling de conexão do banco de dados. A gente vai falar um pouco mais aqui de connection pooling nos módulos mais para frente. Essa arquitetura, então, ela implica, ela tem uma implicação direta no parâmetro que eu acho que é o mais famoso do Postgres, Que é o parâmetro max_connections.

**[03:25]** Ele delimita a quantidade máxima de conexões. Mas a gente não pode simplesmente chegar lá e colocar um valor altíssimo, altíssimo não, um valor alto, por exemplo, 10 mil requisições, um exemplo aqui. Porque pode ser que o sistema operacional que esse banco está rodando não tenha memória suficiente, não tenha memória RAM suficiente para sustentar tantas conexões, pois cada uma delas vai abrir um novo processo dentro do banco de dados. Certo? Cada processo, cada backend process, ele consome recurso. Então, ele tem um outro parâmetro que chama work_mem, que... Essa é a quantidade de memória definida para cada recurso. Então, deixa eu tentar reformular essa frase.

**[04:11]** Cada processo de backend consome recursos, incluindo uma quantidade de memória definida pelo work_mem, que é um outro parâmetro que eu comentei. Então, operações de junção, ordenação, tudo isso vai ocupando memória. Por isso que gerenciar as conexões é uma das otimizações mais críticas que a gente vai precisar fazer na nossa aplicação. Outros tipos de processos são os processos de background, os processos de fundo, vamos dizer assim. Eles são os processos que vão garantir a saúde do banco de dados. Vamos começar aqui pelo walwriter. Ele garante que toda transação seja registrada no write-ahead log antes dela ser comitada.

**[05:01]** Ele é assim o... O defensor da durabilidade, vamos dizer assim. É a personificação da durabilidade. Sabe lá no ESD, o D de durabilidade? O walwriter é a personificação dessa propriedade. Antes que um commit retorne sucesso para a aplicação, ou seja, antes que você saiba que está ok aquele commit, a alteração que foi executada obrigatoriamente já foi escrita no arquivo de log no disco. Então... sei lá, o seu servidor caiu em um milissegundo depois que você fez aquele insert. Não tem problema. Quando você reiniciar o Postgres, ele releu o que está no arquivo que o WAL escreveu e garante que todas as transações comitadas sejam aplicadas nos arquivos de dados.

**[05:51]** Isso garante zero perda de dados depois de uma alteração. Paralelamente a ele aqui, o walwriter está executando lá no banco e tem um outro processo que executa de tempos em tempos, que é o Checkpointer. O Checkpointer vai lendo esses logs que o walwriter foi escrevendo e ele vai gravando isso nos arquivos de dados para que você tenha um tempo de recuperação menor. Então ele é como se fosse um checkpoint mesmo. Ele vai pegar uma foto lá dos seus dados naquele minuto que ele executou. Então, caso você tenha uma falha catastrófica, você consegue recuperar o seu banco em menos tempo por conta do checkpoint, certo? E aqui um último exemplo que eu acho que é um dos mais importantes é o Auto Vacuum.

**[06:38]** Né? Ele é o faxineiro, ele vai removendo as tuplas mortas, Né? As tuplas mortas são versões antigas de linhas, Né? Que são deixadas pelo MVCC, que a gente vai falar um pouquinho mais pra frente. O banco vai inchando, vai ficando cheio de sujeira e vai perdendo performance. Vou tentar aprofundar um pouquinho mais aqui. Se o Auto Vacuum não rodar, ou ele for muito lento, ele vai acabar ocasionando, acho que dois grandes problemas aqui. O primeiro é o Table Bloat, é o inchaço da tabela. Ela vai crescendo em disco, tornando as leituras mais lentas. Mesmo que a quantidade de linhas visíveis seja a mesma, Ele vai ter o histórico de linhas, vai estar lá atrapalhando, então a leitura vai estar cheia de sujeira e vai criar leitura, vai acabar ocasionando leituras mais lentas.

**[07:33]** E a outra coisa que ele pode causar é o Transaction ID Wrap Around, que é um problema catastrófico, onde o banco precisa parar para não corromper os dados que estão neles. Então assim, o Auto Vacuum é essencial e ele sempre tem que ser... Tem que estar em acompanhamento, quem é DBA acompanha a execução dele, para entender se não tem nenhum problema acontecendo nesse caso, certo? Esse aqui são alguns processos mais básicos para a gente entender como o PostgreSQL funciona, né? E como ele lida com a concorrência sem travar. Então assim, na próxima aula, no próximo vídeo, vou falar um pouco mais aqui do MVCC, para vocês entenderem... Como que funciona, então, esse controle de concorrência junto com esses processos aqui.

**[08:26]** Tá bom, pessoal? Até mais!

---

← [Conceitos fundamentais 5](../m01-conceitos-fundamentais/f426-m01-a07-conceitos-fundamentais-5.md) · [Detalhando MVCC](../m01-conceitos-fundamentais/f426-m01-a09-detalhando-mvcc.md) →
