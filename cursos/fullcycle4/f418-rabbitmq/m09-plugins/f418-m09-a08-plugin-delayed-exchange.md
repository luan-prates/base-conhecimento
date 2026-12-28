---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 8
titulo: "Plugin Delayed Exchange"
duracao: "08:33"
status: transcrita
conteudo_id: 16344
video_id: "5eebf44d-af9e-4e38-9999-15246cc434ba"
temas: []
---

# Plugin Delayed Exchange

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Plugin Federation](../m09-plugins/f418-m09-a07-plugin-federation.md) · [Construção de plugins](../m09-plugins/f418-m09-a09-construcao-de-plugins.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver o funcionamento do plugin Delayed Message Exchange, que habilita um tipo de exchange novo no ReptMQ, permitindo que uma vez que se publique numa exchange, ela atrase a entrega para uma fila. E isso permite atender a situações como reprocessamento de erros, se nós não quisermos usar Deadlier Exchange, nós podemos criar uma forma progressiva porque você controla o tempo quando se publica a mensagem, você pode pegar ela ali da fila que você está consumindo e republicar de volta com tempos cada vez maiores para você poder reprocessar e evitar que você reprocesse aquilo ali logo em seguida, diante do erro que já aconteceu.

**[00:48]** Também é possível fazer agendamentos. Vamos supor que é necessário que uma mensagem seja consumida daí 5 minutos. Você não tem controle sobre isso com o ReptMQ, você pode colocar um delay de 5 minutos. Então, ela vai ser entregue daí 5 minutos para a fila, então ela vai chegar para o consumidor com pelo menos 5 minutos de atraso desde quando ela foi publicada. A questão é que para ter essa mágica é utilizado o banco NIGI ali interno, que nós já falamos do ReptMQ, para poder retrair, para ficar ali com o registro dessa mensagem. Então, tem algumas limitações, por exemplo, que nós não temos garantia de entrega, porque se no momento que passou o delay, a Exchange vai fazer a entrega para a fila, e a fila não existe, enfim, você perdeu. Então, essa é uma desvantagem que se tem.

**[01:47]** Também tem algumas questões em relação à performance, que se você tiver muitas, muitas mensagens agendadas, isso pode degradar o Reptime Queue também. Isso aqui tem muitas discussões em relação a esse plugin aqui nessa página que eu estou compartilhando, um plugin que é mantido pela própria ReptMQ, mas também tem um outro ponto que como ele está usando o Nija, se você tem o ReptMQ com o Capri, ele já não funciona, então há um planejamento de migrar não sei se vai ser habilitado para ambos os casos, mas provavelmente a gente vai ter versões ali ainda para o Nija e para o Capri, que é o novo banco de dados.

**[02:33]** Mas eu quero mostrar o funcionamento desse plugin porque ele é útil e eu vejo muitas empresas e desenvolvedores utilizando. No caso, como ele não vem por padrão no WebChemQ, precisa de fazer a instalação manual. Nós podemos pegar já o plugin compilado no formato que o RabbitMQ precisa, aqui na parte de releases, aí no caso, por exemplo, a 4.1 aqui, pegando esse EZ, já é o formato que nós precisamos. Eu já tenho aqui essa versão na minha máquina, então eu vou colocar esse plugin exatamente aqui nessa pasta, porque antes desse run para poder habilitar o plugin, nós vamos fazer aqui o copy, exatamente desse nome que está aqui .ez para a pasta de plugins do ReptMQ.

**[03:35]** Mas não é essa pasta aqui que até a IA está tentando me ajudar. Lembrando que cada versão do ReptMQ tem uma pasta apropriada para isso. Aqui no caso dessa versão que nós estamos utilizando, que é o ReptMQ 4.1, a versão também do plugin é 4.1, porque ela anda alinhada ali com a versão do ReptMQ, é opt barra ReptMQ barra plugins barra o meu plugin. Então ela vai ficar nessa pasta, aí aqui eu vou habilitar o nome do plugin. Vamos fazer aqui, eu estava usando o multi-region da última aula, com o plugin de federation, fazer um DAW, porque ele vai parar tudo, nós podemos rodar de forma mais simples, mas precisa ser com o "-build", para ele poder gerar a nova versão da imagem.

**[04:32]** Então aqui, pode ser up, "-build", "-d". Então ele vai fazer o copy, que também é muito rápido, né? Porque não tem nada que precise baixar, que inclusive já está local. Pronto. Então, vamos chegar aqui. Vou voltar para o Optimic, o normal. Aqui não são aqueles das regiões. Pronto. Então, aqui agora, em tipo de Exchange, temos o xDelayed Message, que nós podemos ver aqui. Eu vou pegar um exemplo para a gente já poder ver isso aqui funcionando. Então eu vou gerar aqui uma nova pastinha em Plugins colocar Eu vou gerar aqui uma nova pastinha em plugins, colocar delete, exchange.

**[05:40]** E aqui eu vou colocar o meu arquivo de publicação. Código padrão que nós já usamos aqui durante o curso, cria conexão, cria o canal. Agora observe esse trecho de código aqui. Na variável exchange temos o nome dela, poderia ter colocado aqui XPTO, não importa. Então eu passo o nome para poder fazer a acessão, aí o tipo de exchange tem que ser o xDelayedMessage. Mas, na verdade, esse tipo aqui vai usar um tipo padrão de exchange. Então é necessário passar em argumentos o xDelayedType, que é justamente apontando para esse tipo, se é direct, topic, headers, enfim.

**[06:30]** Aí tem aqui a criação de uma fila, bind ali e a publicação para a, nós passamos o xdelay, que vai ser o tempo de atraso. Então, fica ali no ninja, depois repassa-se para a fila. Então, esse tempo aqui é em milissegundos, então nesse caso aqui seria de 10 segundos. de 10 segundos. Então vamos fazer aqui a execução desse arquivo. Já vou executar aqui rapidamente, ele vai ter ali a minha fila, tá vendo que ela não vai ter a mensagem, obviamente o management demora um pouquinho, mas nós vamos ver que ele vai demorar pelo menos os 10 segundos para ter essa mensagem disponível aqui na fila.

**[07:30]** Agora sim a mensagem está disponível. Ela tem aqui o xDelay de 10 segundos que está aparecendo ali, e a minha Exchange que aparece aqui do tipo xDelayedMessage, mas no final das contas ela é uma Exchange Direct. Aqui ele mostra o número de mensagens que estão aguardando, que é um parâmetro que pode ser usado depois para análise, aqui é o tipo direct. Aí você faz o bind, se é direct, você faz o bind como está sendo feito aqui no código. Mas ela é muito útil para várias situações, então considere para solucionar situações, às vezes que você teria que fazer a programação com agendamento, às vezes você quer agendar a execução de alguma coisa tem que usar um cron você pode usar o próprio RabbitMQ pra isso

---

← [Plugin Federation](../m09-plugins/f418-m09-a07-plugin-federation.md) · [Construção de plugins](../m09-plugins/f418-m09-a09-construcao-de-plugins.md) →
