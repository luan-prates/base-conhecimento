---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 2
titulo: "Criando container para o RabbitMQ"
duracao: "08:20"
status: transcrita
conteudo_id: 12175
video_id: "9d38c1df-ac91-413b-b9b5-19091fc85e41"
temas: []
---

# Criando container para o RabbitMQ

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Sobre a integração do RabbitMQ com o projeto](../m26-rabbitmq/f344-m26-a01-sobre-a-integracao-do-rabbitmq-com-o-projeto.md) · [Primeiro exemplo com RabbitMQ e Nest](../m26-rabbitmq/f344-m26-a03-primeiro-exemplo-com-rabbitmq-e-nest.md) →

## Transcrição

**[00:00]** Salve, dars, beleza? Continuamos a saga aqui no nosso CodeSix, assim, no catálogo. Agora, na nossa nova saga aqui sobre integração com o RabbitMQ, para poder fechar o arco aí do evento do upload do vídeo, vamos criar um container do RabbitMQ com o Docker para já deixar esse ambiente pronto e a gente vai conectar a nossa aplicação ali no RabbitMQ. Então, bora aqui para o VSCode. Espero que você já tenha feito, como eu mencionei na última aula, o módulo básico de RabbitMQ, para que você saiba os conceitos básicos, está muito recomendado. Então, eu vou colocar aqui um container para o RabbitMQ no Docker Compose.

**[00:46]** Não tem nenhuma configuração diferenciada aqui para a Dev. Então, vou deixar ele aqui. Não preciso habilitar volume, não vejo necessidade. Não sei que você queira guardar as informações das filas, a gente vai usar bastante aqui para... O caminho para você poder guardar as informações do RabbitMQ é exatamente esse var lib aqui, que, por exemplo, eu poderia colocar... RabbitMQData, apontando para cá, mas eu não preciso de nada disso em uma outra configuração, a não ser que você tenha um caso que você vai desenvolvendo, tem que guardar as mensagens, e aí você coloca o volume.

**[01:40]** Enfim, a gente já aprendeu sobre essa questão de volume durante todo o full cycle. Esse rostname não precisa. Vou usar essa imagem aqui, 3.8 Management Alpine, porque vai vir com a interface administrativa e a gente vai conseguir ver ali as filas, as exchanges, consegue brincar com o consumo, publicar mensagens na fila e tudo mais. Então, é uma imagenzinha pequena que vem com a interface gráfica. A porta que a gente precisa expor é apenas a porta da interface web, porque a porta padrão do RabbitMQ, que é 5672, vai estar disponível já dentro da rede do Docker. Não precisa estar exposta, mas isso é o que precisa. E aí é necessário que a gente tenha as duas variáveis aqui para poder definir o acesso à área administrativa.

**[02:31]** Então, se define ali o default user e o default password. Tem o usuário administrativo para poder brincar. Então, pronto com isso aqui. Agora, a gente vai iniciar a nossa aplicação sempre com o MySQL e com o RabbitMQ também, que é necessário para que a gente possa trabalhar. Então, vamos aguardar aqui o DevContainer. Lembrando, se você não estiver usando o DevContainer, faça apenas um docker compose up e ele já vai subir o container também. Como essa imagem já está na minha máquina, não teve que baixar, foi bem rápido. Maravilha. Então, agora a gente tem o RabbitMQ, vamos acessar esse cara. Deixa eu clicar aqui em mais uma aba.

**[03:18]** Então, vai ser 15672. Coloquei a porta certa. 15672. Aconteceu algumas dicas, será que o meu... Rabbit, vamos dar uma olhada. Aqui. Essa aqui, que é a aplicação. Vamos fazer um docker compose ps. O RabbitMQ, por algum motivo, crashou.

**[04:05]** Vamos tentar fazer um warp dele aqui. Aparentemente está ok, porque ele não subiu o container. Agora foi. Ai, que estranho. Bom, deixa eu fazer esse processo aqui, porque a gente está puxando... Deixa eu ver o DevContainer, tem alguma coisa estranha. Ah, está, a gente está puxando a parte de Dev, não é? Então, na verdade, isso aqui está errado. Por isso que eu vi, estranho.

**[04:51]** Tem uma configuração errada ali em cima, então, a gente tem que fazer um docker compose up. Então, vamos fazer um docker compose up. Tem uma configuração errada ali, então, aqui viria para cá. A gente está usando o Dev aqui, no DevContainer. E aqui uma configuração sem o... Eu poderia usar um volume temporário também. O RabbitMQ, se eu for trabalhar de forma intensa com ele, ele vai escrever muitos dados no disco, somente se for intenso. A gente poderia colocar ele aqui também. Inclusive, aquela configuração que eu tinha feito, eu acho que a minha aplicação, essa configuração aqui, é interessante de colocar no Dev.

**[05:49]** Ele está pegando aqui docker compose atual. Inclusive, eu vou até colocar... Ela aqui também. Para a gente poder evitar problema de hora. Lá atrás, quando eu resetei o container para fazer o teste do payload, deu certo, por conta que o horário ali no momento estava ok. Mas isso aqui normaliza para poder evitar problemas. Beleza. Aí aqui no docker compose normal, vamos colocar... A configuração aqui do RabbitMQ também. Beleza. Vamos fazer aqui o rebuild.

**[06:36]** Agora a gente tem aqui a interface. Então, admin, admin, para eu poder entrar. Temos aqui o único nó. E tem muito espaço em disco. Está utilizando aí 150 MB de memória, uma linguagem Erlang, não temos nenhuma conexão, nenhum canal, as exchanges padrões, nenhuma fila. E a parte aqui dos usuários. Então, já estamos prontos aqui com o RabbitMQ. Aí um detalhe importante sobre essa questão aqui das configurações, como a gente lá atrás fez o DevContainer, fez o DevContainer, Jason, não ficar no controle de versão e ter ali um exemplo. Eu estou rodando, inclusive, ele aqui com a parte de dev, que acaba usando o banco de dados aqui com o volume.

**[07:31]** Eu poderia, se eu quisesse, colocar o volume aqui também. E esse outro docker compose, como eu tenho o tempfs, poderia colocar um tempfs aqui para o RabbitMQ também. Esse aqui a gente poderia trabalhar. Inclusive, aqui se eu quisesse mudar, tirar o dev e mudar para o docker compose, o habitual poderia. Apesar que, como às vezes eu reinicio a minha aplicação e eu tenho os dados, se eu reiniciar, eu perco os dados. Então, eu acho que utilizar o docker compose de dev vai ser melhor por enquanto. Show de bola. Então, já temos o RabbitMQ rodando com a interface gráfica web. A gente vai usá-la bastante durante as aulas. Então, vamos avançando aqui para a gente poder fazer essa integração, pessoal.

**[08:18]** É isso aí e até a próxima.

---

← [Sobre a integração do RabbitMQ com o projeto](../m26-rabbitmq/f344-m26-a01-sobre-a-integracao-do-rabbitmq-com-o-projeto.md) · [Primeiro exemplo com RabbitMQ e Nest](../m26-rabbitmq/f344-m26-a03-primeiro-exemplo-com-rabbitmq-e-nest.md) →
