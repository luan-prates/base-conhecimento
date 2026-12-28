---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 13
titulo: "Entendendo o compose.yaml do Swarm"
duracao: "08:42"
status: transcrita
conteudo_id: 16901
video_id: "96c2396c-44c7-46b6-9e26-9a05d937ea9b"
temas: []
---

# Entendendo o compose.yaml do Swarm

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Deploy do projeto com Swarm](../m10-docker-para-producao/f405-m10-a12-deploy-do-projeto-com-swarm.md) · [Atualização e rollbacks em containers](../m10-docker-para-producao/f405-m10-a14-atualizacao-e-rollbacks-em-containers.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos entender os detalhes que estão configurados no arquivo de Docker Compose voltado para o Swarm. Como eu já havia falado em outras aulas aqui no capítulo, um Docker Compose padrão pode funcionar logo de cara no Docker Swarm. O que vai acontecer, às vezes, é ele vai apresentar alguns warnings dizendo que algumas instruções não funcionam, como o próprio build, que ele não faz build. Então ele descarta, ele totalmente ignora. Já outras instruções, pode fazer ele dar um erro, você vai lá e faz a correção também. Então eu criei esse arquivo juntamente com o compose.prod.yml é o ComposeProdSwarm.yml e tem vários comentários que servem como material adicional para que você entenda as configurações além do que eu vou falar aqui na aula. Então, como eu já disse, em grande parte, vamos dizer que ele é uns 90% igual ao que nós tínhamos feito antes. Mas a primeira diferença em relação à rede, que antes utilizávamos Bridge, que era uma rede virtualizada que ele criava para comunicação dos containers mas quando você está com o swarm na verdade dá até para trabalhar com a bridge com um no só mas quando você tem esses vários nós precisa da rede overlay que é uma rede preparada para essa comunicação distribuída então a diferença foi essa do restante é igual em questão dos volumes não mudou nada Tem aqui também o volume do applogs. Aí tem as configurações dos dois arquivos, a parte de configs que eu já tinha falado, a parte de secrets também que mudou. Aí vem o primeiro serviço. Não temos nenhuma diferença em imagem, network. Agora, aqui na porta, apesar de não ter nenhuma diferença, eu coloquei uma forma

**[02:06]** mais elegante, se quisermos passar. No final das contas, o que está acontecendo é essa forma quando eu faço a exposição de porta, que nós vamos usar o ingress. Estamos publicando na porta 80, mas vai ser o ingress que vai organizar tanto a saída quanto a entrada das chamadas que estão acontecendo. Então, ele faz ali o load balancer entre os nós, enfim, nós já conversamos sobre isso também. Aí tem a configuração dos arquivos do nginx que já vimos feito. E na parte de dependências tem uma diferença substancial, porque no arquivo padrão dependências, poderia olhar o nível do container, se o serviço iniciou, se o serviço iniciou, está saudável. O Docker Swarm não tem isso. O Depends On é apenas uma lista comum. O que você vai fazer é apenas colocar... Ah, o Nginx depende do app.

**[03:18]** e fazer a configuração do health check. O health check que vai garantir se o serviço está de pé ou não, só me começa a apresentar alguns alertas na hora de você fazer a sua configuração. Através desse próprio health check, vamos supor que o app não esteja funcionando, o próprio Nginx já vai começar a apresentar problemas também. Na parte de deploy teve as três réplicas configuradas para o nginx, reservations e uma mudança. E tem a parte do restart policy. Temos o restart padrão. Esse restart não funciona no Docker Swarm. Tem lá as opções always, failure, unless stopped.

**[04:09]** Nada disso vai funcionar, ele vai ignorar totalmente. Se você quer criar uma política de restart, tem que ser dentro de deploy. Nas condições descritas, ele vai reiniciar apenas se falhar com esse condition on failure. vai tentar no máximo 3 tentativas e o delay entre as retentativas é de 5 segundos tem o window que determina uma janela que se caso ele rodar por 30 segundos é como a janela para poder analisar se tá ok se ele rodou 30 segundos sem falhar então ele reseta o contador de retentativas então a política mais específica, podemos especificar mais informações para poder adequar a um contexto ao contrário de um Docker Compose padrão. O login não mudou nada, login, labels, a mesma coisa. Para o caso da imagem, a build é mais uma instrução que não é reconhecida, então não precisa nem colocar aqui, a não ser que quiséssemos fazer o build localmente dessa imagem, poderia deixar, até que isso não tem problema.

**[05:19]** Parte de networks não mudou. Secrets está especificado como estava antes. Logs, nada. Depends on, como eu já falei, não pode ser específico. Tem que ser apenas uma lista. Deploy não mudou nada. Aí vem esses dois blocos que determinam como nós vamos atualizar esse serviço. E como vai ser feito o rollback? Aqui nós estamos dizendo, com o paralelismo igual a 1, que ele vai atualizar uma réplica por vez, esperando um delay de 10 segundos entre as atualizações. Inicia uma nova versão antes de parar a antiga, justamente para que a gente tenha um Dá um time e se falhar, ele faz o rollback, ou seja, se eu não conseguir fazer o deploy, ele tira as instâncias, deixa as instâncias antigas ou até recria elas se for necessário. Aqui na parte de rollback, temos também como é feito o rollback, uma réplica por vez e uma espera de 5 segundos entre elas. Existem também outras opções que podem ser passadas. Então, aqui nós já podemos trabalhar com esse rollback automatizado e organizar como ele vai fazer as atualizações. Cada tipo de aplicação pode ter uma necessidade. O restart tem só outros tempos em relação ao nginx. Login labels são a mesma coisa.

**[07:09]** E aqui tem uma diferença em relação ao Secured Ops. No momento, o Secured Ops não é suportado, então não dá pra trabalhar aqui com SecComp ou AppArmor, no caso do Swarm. Você pode trabalhar apenas com Capabilities. Então, drop todas e habilite apenas as que sejam necessárias. Na parte do Postgres, imagem é a mesma coisa, Network é a mesma coisa, variável de ambiente, Secret A única diferença em relação àquele Placement Constraints Justamente para poder criar o banco de dados apenas no nó específico e o volume lá Mas tem a parte do Shared Memory Size que ele não é compatível também, no momento não temos como habilitar essa opção no Suave. Inclusive essa opção aqui também, eu vou até removê-la, ela ficou aqui de gaiata no navio.

**[08:18]** Então, esse aqui é o Docker Swarm. Temos basicamente as opções de restart, mais apuradas, e como que vai ser feito o deploy, se eu quero esse zero-downtime, obviamente nós vamos acabar querendo, e como vai ser feito o rollback. De resto, vai ser o gerenciamento dos comandos, como você vai fazer o rollback e os novos deploys da aplicação.

---

← [Deploy do projeto com Swarm](../m10-docker-para-producao/f405-m10-a12-deploy-do-projeto-com-swarm.md) · [Atualização e rollbacks em containers](../m10-docker-para-producao/f405-m10-a14-atualizacao-e-rollbacks-em-containers.md) →
