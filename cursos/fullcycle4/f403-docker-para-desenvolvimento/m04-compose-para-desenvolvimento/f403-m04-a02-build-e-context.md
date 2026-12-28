---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 2
titulo: "Build e context"
duracao: "03:32"
status: transcrita
conteudo_id: 14686
video_id: "38d9149f-7a23-4bf4-b29e-1a80daa9315a"
temas: []
---

# Build e context

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Escolha do nome de arquivo Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a01-escolha-do-nome-de-arquivo-docker-compose.md) · [CMD e Entrypoint no Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a03-cmd-e-entrypoint-no-docker-compose.md) →

## Transcrição revisada pela plataforma

Continuamos a nossa saga aqui no nosso curso de Docker para desenvolvimento. Agora, vamos começar a montar o nosso Docker Compose para desenvolvimento, utilizando o arquivo docker-compose-dev.yaml. Então, vamos já para o nosso arquivo. Lembrando que não precisamos mais daquela instrução "version" dentro do YAML. Às vezes, você pode encontrar alguns arquivos que, ao rodar o Docker Compose, dão um aviso.

Eu já tenho aqui o meu service "web". Normalmente, usamos o build. Uma vez que temos, neste próprio diretório, um arquivo chamado apenas "Dockerfile", mas o nosso arquivo Dockerfile tem o sufixo "dev", o docker-compose não conseguirá encontrar esse arquivo logo de cara. Portanto, o build permite mais opções. Vamos definir o "context" para que ele continue pegando exatamente desta pasta, e o "dockerfile" será o nosso dockerfile dev. Esse "context" é exatamente a pasta que você deve apontar para que ele busque o seu arquivo.

Agora, é preciso ter muito cuidado ao colocar o seu arquivo dockerfile em uma pasta, pois, quando você utiliza o copy — no nosso caso, não temos o copy — ele usará como referência o context em execução no momento. Ajuste os caminhos para que não ocorram surpresas ou erros.

Vamos executar um "docker-compose up" para verificar o resultado. Inclusive, verifiquei se não havia nada semelhante; na verdade, agora preciso utilizar o "-f", pois o docker-compose não encontrará o dockerfile. Em seguida, executarei um "docker-compose down" para certificar-me de que não há resíduos, e depois o "up". Agora, já tenho o docker executando e podemos acrescentar o volume, que é essencial para sincronizar os arquivos com o container.

O erro ocorrido foi devido à ausência do package.json. O script start.sh foi executado, mas não encontrou o package.json para realizar o npm install; agora, ele consegue fazer o install e já está disponível para que possamos utilizar o "docker-compose exec web bash". O bash está presente e, posteriormente, abordaremos essa questão para facilitar a execução de comandos. Note que faltou o "web". Assim, os arquivos estão configurados e já temos um build mais personalizado. Outras opções podem ser passadas no build; utilizaremos os argumentos posteriormente, mas isso já é suficiente.

Seguimos nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** E aí, beleza? Continua a nossa saga aqui no nosso curso de Docker para desenvolvimento. Agora nós vamos começar a montar o nosso Docker Compose para desenvolvimento. E nós vamos usar aquele arquivo docker-compose-dev.yaml. Então, bora aqui já para o nosso arquivo. Lembrando que a gente não precisa mais daquela instrução version aqui dentro do yaml. Às vezes você pode encontrar alguns arquivos ali, quando você roda o Docker Compose, ele dá o aviso, tá? Então, eu já tenho aqui o meu service web. Normalmente, a gente usaria aqui o build. Uma vez que a gente tem aqui nesse próprio diretório que eu vou rodar, um arquivo chamado apenas de Dockerfile, mas o nosso arquivo Dockerfile tem o sufixo dev, então o docker-compose não vai conseguir encontrar esse cara logo de cara.

**[00:54]** Então, esse build permite mais opções. Nós vamos colocar aqui o contexto para ele continuar pegando exatamente dessa pasta, mas o dockerfile vai ser exatamente o nosso dockerfile dev. Então, esse contexto aqui é exatamente a pasta que você vai apontar para ele pegar o seu arquivo. Agora, tome muito cuidado com isso na hora que você coloca o seu arquivo dockerfile numa pasta, porque quando você está fazendo o copy, no nosso caso aqui a gente não tem o copy, ele vai usar como referência o contexto que você está executando ali no momento. Então, ajuste os caminhos para que você não tenha surpresas ou erros quaisquer. Então, vamos rodar aqui um docker-compose-up para ver o resultado disso aqui. Inclusive, deixa eu até ver se eu não tenho nada igual.

**[01:52]** Inclusive, eu tenho que começar a fazer a partir de agora aqui com o "-f", porque ele não vai conseguir encontrar também o docker-file. Então, eu vou fazer um down apenas para ver se eu não tinha nada aqui de lixo. Então vou fazer um down apenas para ver se eu não tinha nada aqui de lixo, então eu faço up e agora eu já tenho aqui o meu docker executando e aqui nós podemos acrescentar já o volume, o volume que é a informação que nós já sabemos que é essencial aqui, para que a gente sincronize os arquivos lá para dentro do container. Exatamente ele deu o erro aqui porque ele não achou o package.json.

**[02:37]** Ele vai executar o script do stat.sh e não vai conseguir encontrar para poder fazer o npm install então agora ele consegue ali fazer o install ele já está disponível pra que a gente possa fazer no docker compose exec web bash, eu tenho o bash lá e eu tenho que sempre lembrar costume, né, depois a gente vai falar sobre essa questão aqui pra poder facilitar a execução de comandos eu posso fazer o bash aqui é, na verdade Depois a gente vai falar sobre essa questão aqui para poder facilitar a execução de comandos. Eu posso fazer o bash aqui. Na verdade, faltou o web. Pronto, né? Então, tenho aqui os arquivos. Já estamos aqui com o nosso build mais personalizado. Tem outras opções também que podem ser passadas no build.

**[03:27]** A gente vai até usar depois os argumentos, mas isso aqui já é suficiente. Maravilha, pessoal, então vamos seguindo a nossa saga, é isso aí e até a próxima.

---

← [Escolha do nome de arquivo Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a01-escolha-do-nome-de-arquivo-docker-compose.md) · [CMD e Entrypoint no Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a03-cmd-e-entrypoint-no-docker-compose.md) →
