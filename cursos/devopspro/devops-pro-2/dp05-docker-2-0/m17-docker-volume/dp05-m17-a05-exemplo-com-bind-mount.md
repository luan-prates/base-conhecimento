---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 5
titulo: "Exemplo com Bind Mount"
duracao: "05:56"
status: transcrita
conteudo_id: 527
video_id: "06b1e929-9250-47c7-a332-9046c217ea12"
temas: []
---

# Exemplo com Bind Mount

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Bind Mount no Windows](../m17-docker-volume/dp05-m17-a04-bind-mount-no-windows.md) · [Docker Volume](../m17-docker-volume/dp05-m17-a06-docker-volume.md) →

## Transcrição

**[00:00]** Vamos rodar agora um outro exemplo prático aqui do bind utilizando containers, certo? Eu já rodei aqui com você o Nginx rodando em containers. Se eu vir aqui, docker container run menos d menos p 808080 Nginx, eu vou rodar aqui o Nginx, que é um servidor web também utilizado como proxy reverso e eu consigo rodar aqui páginas estáticas ou aplicações web dentro do end next eu viro aqui na colocar localhost 8080 tal eu tenho aqui o Nginx rodando. Mas agora vamos fazer diferente.

**[00:52]** Eu vou fazer o seguinte, eu vou pegar aqui, vou entrar aqui no meu diretório aula, vou subir aqui com o VS Code, vou abrir aqui o VS Code, e eu vou criar aqui um diretório HTML e vou criar um arquivo index.html e vou fazer o seguinte vou criar aqui um arquivo sei lá botar aqui o teste aula doc e eu vou fazer o seguinte agora eu vou criar um enginex para rodar aqui na essa página essa página teste de aula doc eu poderia criar uma imagem para rodar ali de forma estática utilizando uma imagem baseada no endnex poderia mas eu quero aqui trabalhar com o volume e fazer o bind para mostrar para você certo certo? E aí, a gente vai fazer aqui diversas formas de uso aqui do bind.

**[01:46]** A gente vai utilizar vários comandos diferentes, várias possibilidades. A primeira é a seguinte, deixa eu pegar aqui docker container rs, matar esse carinha e vir aqui, docker container rm-f, colar aqui, beleza. E a primeira forma que eu vou fazer o seguinte eu vou mapear aqui esse volume aqui esse diretório html no diretório lá do enginex onde eu pego a página index pra hospedar no enginex que é o sr share enginex hX HTML. Então, o que eu vou fazer aqui? Eu vou utilizar o comando do NGINX aqui, certo?

**[02:31]** De execução. Só que agora eu vou passar aqui um parâmetro. E eu tinha mostrado pra você antes, aqui, o uso do mount. No vídeo anterior eu mostrei utilizando o mount, mas eu tenho um atalho aqui. Eu tenho uma forma mais fácil de utilizar eu posso vir aqui e utilizar o menos v posso passar aqui a flag v e colocar aqui direto pwd, cadê aqui? dólar, aparente pwd colocar aqui barra html, certo? Mapeando aqui o diretório html, colocando aqui dois pontos em seguida e o diretório aqui que eu preciso mapear lá no NGINX.

**[03:20]** O sr barra share barra nx, barra html, certo? Dessa forma aqui. E aí eu executo. Dessa forma com o "-v", ele também funciona. Ele já identifica aqui que eu estou passando um diretório da minha máquina local e vai lá, mapeia aqui no diretório aqui do container. Muito mais parecido até com o PortBind, com o Publish de porta de container. Se eu vir aqui, docker container ls, tá aqui rodando. Se eu vir aqui, olha lá, teste a aula docker. Legal. Então, eu mapeei aqui o meu diretório direto lá no container.

**[04:07]** Mas eu posso fazer uma parada diferente também. Eu posso mapear um arquivo específico. Não só o diretório. Eu posso mapear um arquivo. Não quero mapear o diretório inteiro. Eu quero só o arquivo. Então, eu posso também mapear direto aqui o index.html. direto aqui o index.html, dessa forma aqui, eu pego meu container novamente, docker container rm, menos f, deleto aqui, certo? E vou utilizar aqui a mesma coisa vou botar aqui o meu comando, só que agora, ao invés de ir no html, na pasta html, eu boto aqui, ó index.html. E aqui no final, eu vou colocar aqui também, barra index.html.

**[04:53]** Poderia até colocar outro nome de arquivo. Poderia colocar htm, poderia colocar aqui qualquer outro nome de arquivo. Eu estou mapeando só o arquivo. E aí eu executo. Se eu vir aqui, novamente tá lá, ó, ele funciona aqui de boa eu já tenho mapeado novamente então eu posso utilizar aqui o "-v", e eu posso mapear também não só o diretório, mas eu também posso mapear o arquivo, mas como eu disse eu tenho vantagens e tenho desvantagens, o gerenciamento aquiar o arquivo mas como eu disse eu tenho vantagens e tem desvantagens o gerenciamento aqui do meu arquivo ele não é feito pelo doc ele é feito direto aqui por mim isso pode trazer alguns problemas vulnerabilidades e até comprometer ali o container caso eu execute ali uma exclusão de arquivo ali no meio da execução do meu container. Então, agora a gente vai aprender a segunda forma de trabalhar com volume, com storage em containers com o doc, que é utilizando a abordagem de volume gerenciado pelo doc.

---

← [Bind Mount no Windows](../m17-docker-volume/dp05-m17-a04-bind-mount-no-windows.md) · [Docker Volume](../m17-docker-volume/dp05-m17-a06-docker-volume.md) →
