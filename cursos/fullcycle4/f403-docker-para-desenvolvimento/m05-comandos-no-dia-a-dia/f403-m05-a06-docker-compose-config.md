---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 6
titulo: "Docker compose config"
duracao: "02:57"
status: transcrita
conteudo_id: 14707
video_id: "77563290-095e-46ad-807b-6e5448cdc1fd"
temas: []
---

# Docker compose config

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Logando no container com usuário root](../m05-comandos-no-dia-a-dia/f403-m05-a05-logando-no-container-com-usuario-root.md) · [Variáveis de ambientes pre-definidas do Docker Compose](../m05-comandos-no-dia-a-dia/f403-m05-a07-variaveis-de-ambientes-pre-definidas-do-docker.md) →

## Transcrição revisada pela plataforma

Continuamos essa saga aqui no nosso Docker para desenvolvimento. Tem um comando que eu já mostrei no capítulo anterior, mas agora eu vou frisar essa aula para poder ficar registrado, e esse comando vai ser muito útil. Ele vai ser usado muito eventualmente, mas ele é muito importante.

Ele vai mostrar ali definitivamente qual vai ser o manifesto YAML que o Docker Compose vai usar para poder levantar os seus containers. Nós utilizamos, no capítulo anterior, o comando docker-compose config. O docker-compose config é justamente o comando que vai te mostrar como vão ser levantados os containers.

Inclusive, tem até algumas informações a mais, né, por questão de porta ali, porque quase sempre a gente está usando porta com TCP, então eu posso passar protocolo e outras coisas assim. Então, esse aqui seria o Docker Compose que a gente estaria utilizando. É totalmente focado em dev, mas às vezes você tem um Docker Compose como esse aqui, que tem profiles, às vezes tem a questão do override junto também.

Vamos supor que eu quero ver como vai ficar quando eu passar o profile nginx. Então, eu coloco o profile nginx. E ele vai mostrar que é o web2, vai mostrar o web1, está aqui o nginx. Ficou bem maior do que está definido ali no arquivo, até o bind lá do volume que nós tínhamos colocado.

Então, isso aqui serve para fazer debug também, para você poder entender. Muitas vezes você está executando ali e não está dando certo. Ah, não, espera aí, isso aqui está errado. Então, você acaba fazendo a correção.

E, no caso do override aqui, se você estiver executando apenas o docker-compose, ele vai puxar o override, se existir. Então, lembre-se disso também. Mas, se você quiser ver como vai ser o dev, que a gente está sempre especificando ele, e o docker-compose override também, aí pronto, a gente está misturando tudo.

Se eu não me engano, vai ter aquele bind lá do MySQL para a porta 30.060. Cadê? Aqui, com as variáveis de ambiente do docker-compose, para que o seu project-file seja docker-compose-dev. Estou colocando aqui direto, sem o export. Se eu fizer dessa forma aqui, aí pronto, ele vai pegar o arquivo docker-compose-dev.

Então, lembre-se sempre que esse comando vai te ajudar em algum momento. 

Vamos seguir na nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, 10! Beleza? Continuamos essa saga aqui no nosso Docker para desenvolvimento. Tem um comando que eu já mostrei no capítulo anterior, mas agora eu vou frisar essa aula para poder ficar registrado e esse comando vai ser muito útil. Ele vai ser usado muito eventualmente, mas ele é muito importante. Ele vai mostrar ali definitivamente qual vai ser o manifesto YAML que o Docker Compose vai usar para poder levantar os seus containers. Nós utilizamos no capítulo anterior o comando docker-compose-config. O docker-compose-config é justamente o comando que vai te mostrar como que vai ser levantado os containers. Inclusive tem até algumas informações a mais, né, por questão de porta ali, porque quase sempre a gente está usando porta com TCP, então eu posso passar protocolo e outras coisas assim, então esse aqui seria o Docker Compose que a gente estaria utilizando, é totalmente focado no Dev, mas às vezes você tem um Docker Compose como esse aqui que tem profiles, às vezes tem a questão do override junto também.

**[01:07]** Então, vamos supor que eu quero ver como que vai ficar quando eu passar o profile nginx. Então, eu coloco o profile nginx. Aí ele vai mostrar que é o web2, vai mostrar o web1, está aqui o nginx, ficou bem maior do que está definido ali no arquivo, até o bind lá do volume que nós tínhamos colocado. Então, isso aqui serve para fazer debug também, para você poder entender. Muitas vezes você está executando ali e não está dando certo, ah, não, espera aí, isso aqui está errado. Então, você acaba fazendo a correção. E aí, no caso do override aqui, se você estiver executando apenas o docker-compose, ele vai puxar o override se existir, então lembre-se disso também mas se você quiser ver como que vai ser o dev que a gente está sempre especificando ele e o docker compose override também aí pronto, a gente está misturando tudo se eu não me engano vai ter aquele bind lá do MySQL para a porta 30.0.60, né? Cadê? Aqui, ó. com as variáveis de ambiente do docker-compose, para que o seu project-file seja docker-compose-dev, estou colocando aqui direto, sem o export, se eu fizer dessa forma aqui, aí pronto. Ele vai pegar o arquivo docker-compose-dev.

**[02:47]** Então, lembre-se sempre que esse comando vai te ajudar em algum momento. Maravilha? Então vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Logando no container com usuário root](../m05-comandos-no-dia-a-dia/f403-m05-a05-logando-no-container-com-usuario-root.md) · [Variáveis de ambientes pre-definidas do Docker Compose](../m05-comandos-no-dia-a-dia/f403-m05-a07-variaveis-de-ambientes-pre-definidas-do-docker.md) →
