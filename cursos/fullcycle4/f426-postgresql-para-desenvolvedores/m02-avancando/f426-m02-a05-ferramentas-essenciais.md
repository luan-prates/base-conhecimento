---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 5
titulo: "Ferramentas essenciais"
duracao: "07:03"
status: transcrita
conteudo_id: 18698
video_id: "f6a3a26b-ef66-4476-bb1a-a5678445da45"
temas: []
---

# Ferramentas essenciais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Pooling](../m02-avancando/f426-m02-a04-pooling.md) · [Isolamento](../m02-avancando/f426-m02-a06-isolamento.md) →

## Transcrição

**[00:00]** Bom, então vamos falar aqui de algumas ferramentas essenciais. O PID Bouncer e o PID Pool 2. Como eu falei no vídeo anterior, a melhor prática seria a gente ter uma camada dedicada para fazer gerenciamento de conexões. Um Connection Pooler. Os dois principais são esses aqui, o PID Bouncer e o PID Pool 2. O PID Bouncer é o mais popular. Ele tem três modos de função, de ação. Ele tem o Session Pooling, que é o modo padrão. A conexão é reutilizada após o fim da sessão. Tem o Transaction Pooling, que a conexão é liberada depois que é feito um commit ou um rollback.

**[00:48]** O Transaction geralmente é o modo ideal para a maioria das aplicações web. E o statement pooling, que é a conexão liberada após cada comando. Ele funciona assim, quando você tem que ter um controle agressivo de conexões, né? Então cada comando ele vai liberar a conexão. Mas ele é raramente utilizado, assim, eu não consigo pensar em um... passo aqui em um processo que exija o statement pooling, né? Geralmente o transaction já resolve o problema da maioria dessas aplicações, tá bom? Então o transaction libera a cada commit, libera a conexão a cada commit ou a cada rollback. Mas o que é importante destacar aqui do transaction pooling, né? Se você está usando esse modo, você não pode usar features de sessão, como set local ou tabelas temporárias, né?

**[01:51]** Porque o PID Bouncer pode te dar uma conexão diferente para cada transação. Se sua aplicação precisa ser agnóstica à conexão, então talvez tenha que tomar um pouco de cuidado na hora que for utilizar o PID Bouncer, certo? A outra ferramenta que a gente tem aqui é o PID Pool 2. Ele é mais robusto do que o PID Bouncer. Ele, além de oferecer a funcionalidade de pooling, ele oferece também o balanceamento de carga e replicação. Ele é mais complexo de ser implementado, ele é uma ferramenta mais complexa no geral. O PID Bouncer geralmente atende tranquilamente...

**[02:40]** as aplicações web, mas caso você precise ter também esse controle de balanceamento, o PID Pool 2 acaba resolvendo isso para você, certo? Um outro ponto crucial para o gerenciamento de conexões são os timeouts. Os timeouts, eles evitam que consultas ou locks, algum lock do banco de dados, fiquem presos lá indefinidamente. Existe um comando que é o statement timeout. Não é um comando, é uma variável. Que ela limita o tempo de execução de uma consulta. Então, vamos lá. Se eu botar aqui que cada consulta tem um statement timeout de 5 segundos.

**[03:27]** Se por acaso ela ficar mais de 5 segundos em máquina, com lock ou alguma coisa assim, o próprio Postgres vai lá e derruba essa... Essa query, né? Uma outra variável que tem é o lockTimeout. O lockTimeout limita o tempo que uma consulta espera por um lock. Então, é parecido com o statementTimeout, só que o statement limita o tempo de execução. O lockTimeout limita o tempo de lock, de espera por um lock. Existe um terceiro aqui. Acabei não colocando no slide, mas também é bem importante, que é o Idle In Transaction Session Timeout.

**[04:13]** Ele mata transações que ficam abertas e ociosas por algum bug na aplicação. A gente chama de transação zumbi, perdida, alguma coisa assim. Essas transações, como elas ficam abertas em idle, elas impedem que o vacuum, a gente falou do vacuum lá no módulo 1, elas impedem o vacuum de funcionar e acabam segurando os locks do banco de dados. Então, em produção principalmente, é essencial a gente configurar essa outra variável, que é o Idle In Transaction Session Timeout. Certo? Eu acho que é legal, vamos fazer uma simulação simples aqui. Não chega a ser uma prática completa, mas uma simulação de um timeout aqui, só para vocês entenderem como que o banco retorna isso, né? O que ele faz com essa aplicação.

**[05:10]** Vamos abrir aqui então o terminal e vamos setar essa variável aqui. Vamos lá. Status timeout. Vamos setar ela aqui por pouco tempo, né? Pra gente testar aqui 100 milissegundos. Em produção, claro, 100 milissegundos pra muitas aplicações talvez não seja suficiente. Mas só pra gente testar aqui, vamos setar ela em 100 milissegundos. Statement, escrevi errado? Statement... Escrevi, faltou um E aqui, ó. Não pode. Statement timeout. Pronto. Setou. Beleza, então agora é 100 milissegundos. Vamos fazer um select?

**[05:56]** E forçar ele a demorar 5 segundos. Ou seja, não vai dar pra terminar. Esse select vai esperar aqui 5 segundos. É um sleep de 5 segundos. A gente tem que ver uma mensagem de timeout depois de 100 milissegundos. Tá aí. Cancelando o comando por causa do tempo de espera. A gente pode variar isso. Vamos lá. Se a gente botar, sei lá, 1000 milissegundos aqui. Só pra gente ter mais tempo aqui. Ele vai lá e... Um segundinho, tá aí, cancelando o comando para o tempo de espera do timeout. Então, é legal a gente ver isso em funcionamento, mostrar que o gerenciamento de conexões e o gerenciamento de timeout talvez seja uma das coisas mais importantes para a gente evitar aqui grandes problemas na nossa produção e também conseguir aumentar a escala e quantidade de usuários da nossa aplicação. Certo?

**[06:49]** Então, assim, sobre gerenciamento de conexões e pooling, acho que a gente encerra por aqui. No próximo módulo vamos falar um pouquinho sobre isolamento e níveis de transação. Certo? Até mais, pessoal!

---

← [Pooling](../m02-avancando/f426-m02-a04-pooling.md) · [Isolamento](../m02-avancando/f426-m02-a06-isolamento.md) →
