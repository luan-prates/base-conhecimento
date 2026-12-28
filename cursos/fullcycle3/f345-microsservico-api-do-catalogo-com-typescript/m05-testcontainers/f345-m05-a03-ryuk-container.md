---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Testcontainers"
aula: 3
titulo: "Ryuk container"
duracao: "06:49"
status: transcrita
conteudo_id: 13788
video_id: "efd590dd-cb6a-4869-8de9-1fb27dc37f2a"
temas: []
---

# Ryuk container

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Testcontainers](f345-m05-testcontainers.md)

← [Primeiro exemplo testcontainers e elasticsearch.](../m05-testcontainers/f345-m05-a02-primeiro-exemplo-testcontainers-e-elasticsearch.md) · [Debug com testcontainers](../m05-testcontainers/f345-m05-a04-debug-com-testcontainers.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuamos a saga aqui, a nossa API do catálogo Agora nós vamos falar sobre Algo bem interessante Que começou a rodar ali com o Nintendo Containers Que é o Container Ryuki Talvez você não tenha ouvido falar Esse nome, mas esse nome Ele é bem famoso Aí para o pessoal que acompanha Mangás e animes Esse nome se refere A um deus da morte De um desenho chamado de Death Note. Nesse desenho tem ali os deuses da morte, tem um caderninho que eles escrevem o nome das pessoas, eles sabem quantas pessoas devem viver, então eles controlam ali quanto que as pessoas vivem. E esse container, ele é um ceifador de outros containers.

**[00:47]** Ele é um deus da morte dos outros containers. Na verdade, a gente pode chamar ele de sidecar, se a gente quiser se fundamentar com os conceitos de tecnologia. Vamos imaginar que, à medida que você vai rodando os seus testes, você vai montando ali os seus containers, vai criando coisas complexas e com o teste de containers a gente não cria somente containers eu posso criar volumes, networks, posso fazer até build de imagem enfim, a gente pode fazer um monte de coisas e esses recursos acabam se tornando um lixo ali para Docker porque a gente vai criando essas coisas e até mesmo containers que vão sendo executados não é legal que eles continuem sendo executados que em algum momento eles acabem morrendo então o Ryuk tem o intuito justamente de fazer uma limpeza, ele fica rodando ali, depois de um tempo ele vai ceifando os recursos que não estão sendo utilizados.

**[01:48]** Então, vamos aqui para o nosso projeto. Eu vou rodar novamente os testes aqui. Na verdade, só aquele teste que a gente tinha rodado antes. Quando a gente olha aqui agora, você vai ver que ele levantou o Ryuk. O Ryuk não é rodado de forma obrigatória. Dependendo de como você executa o teste de containers, ele nem vai ser executado. Depende da forma que você está rodando os containers. Sempre que você está pedindo para ele criar um container novo aqui que ele não reuse, depois a gente vai ver esse conceito de reuso então ele vai ficar rodando o Ryuki se depois você fizer aqui um docker compose melhor docker ps Ryuki acabou matando o container e também se matando algo que não acontece no anime, que o deus da morte não poderia morrer, mas ele acaba sendo morto.

**[02:52]** Aproveitando também a oportunidade aqui dessa aula, que a aula é bem simples, o que eu recomendei de vocês darem uma olhada no código-fonte container, é importante. Porque você vai entender o que está sendo habilitado aqui. O test container não somente roda o container. A gente pode colocar uma série de configurações, em termos de networks, variáveis de ambiente, ou outras configurações, para deixar esse container propício para testes, deixar esse container mais leve. Olha que interessante para esse container do Elasticsearch que a gente tem o discovery type single node, que é igualzinho ao que a gente está usando, que é o que normalmente é usado para desenvolvimento.

**[03:40]** E ainda é acrescentado aqui... Eu perdi o arquivo, está sendo acrescentado uma configuração para poder habilitar aqui o uso de memória a gente poderia até habilitar isso aqui de outra forma mas tem vários métodos que vão permitir que você copie um arquivo para o container ele vai facilitar muito o seu ambiente de configuração desse container. Então, aqui está sendo especificado essa opção aqui, que é uma opção do Java, o XMX, para que a gente use, se eu não me engano, o XMX é o máximo de memória que pode ser utilizado. O máximo de memória. Lembrando aqui meus tempos de Java.

**[04:27]** Então, ele pode usar no máximo aqui 2 GB, mas eu poderia fazer uma configuração mais modesta, não preciso de tanta memória, assim, pela logic search, poderia colocar 512, né? Até uma configuração poderia colocar no nosso próprio container aqui de desenvolvimento, né? Pegar aqui, acrescentar também também, posso acrescentar via variável de ambiente. E aqui tem um startup timeout, que ele está, na verdade, está batendo com o seu tempo do teste ali. Aqui nós temos 120 mil segundos que vai acabar sendo 2 minutos, que é 60x2. Então, 2 minutos que ele está configurando aqui para poder iniciar, a gente poderia justamente colocar um tempo bem próximo aqui.

**[05:30]** e também tem outras configurações de como ele está rodando tem às vezes algumas configurações de portas também sempre dê uma olhada e você vai entender as configurações que estão ali às vezes algumas configurações que você não quer utilizar mas normalmente quando você pega esse test container a ferramenta do test container, se você está pegando o Keycloak, o Elasticsearch, o WebTMQ, o Apache Kafka, sempre vão vir com configurações interessantes para desenvolvimento. Mas às vezes algumas podem não ser compatíveis com o que você precisa, mas normalmente é focada. Às vezes, se você pegar um container, um teste container de terceiros, que é possível você ter uma lib ali, poder puxar o MySQL, sei lá, MySQL já tem oficial, mas pode puxar terceiros, às vezes não tem as configurações devidas, então sempre dê uma olhada nisso, vai garantir que você tenha um container rodando em performance.

**[06:25]** Show de bola, pessoal. Então, Ryuki é um conceito interessante. Não tenho ideia por que isso foi feito, mas o nome casa muito bem. Ryuki ali é bem interessante você olhar porque remete a esse anime. Inclusive, se você não viu, se você gosta de animes, anime bem bacana que traz vários questionamentos interessantes em termos filosóficos, de sociedade também. Então, vamos continuar nossa saga. É isso aí.

---

← [Primeiro exemplo testcontainers e elasticsearch.](../m05-testcontainers/f345-m05-a02-primeiro-exemplo-testcontainers-e-elasticsearch.md) · [Debug com testcontainers](../m05-testcontainers/f345-m05-a04-debug-com-testcontainers.md) →
