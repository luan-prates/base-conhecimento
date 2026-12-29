---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 17
titulo: "Comandos importantes do Docker Compose"
duracao: "06:44"
status: transcrita
conteudo_id: 567
video_id: "addc8320-0258-49f5-ad87-8eb72f11f993"
temas: []
---

# Comandos importantes do Docker Compose

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Profiles](../m22-docker-compose/dp05-m22-a16-profiles.md) · [Quiz 10](../m23-quiz-10/dp05-m23-a01-quiz-10.md) →

## Transcrição

**[00:00]** Antes da gente encerrar aqui esse capítulo sobre Docker Compose, eu quero revisar alguns comandos do Docker Compose e te apresentar aqui alguns comandos novos que vão te ajudar bastante na hora de trabalhar com Compose e fazer com que você tenha muito mais produtividade. Então, eu vou tirar aqui os profiles, tá? Para não atrapalhar aqui. O Envy não vai ter problema. Mas vamos revisar aqui os comandos que a gente viu. O primeiro é o docker-compose-up, para garantir que ele vai desabilitar o terminal e não vai prender o terminal como tinha feito.

**[00:53]** E aqui, ó, menos d dessa forma. E eu também posso passar o menos build aqui, menos menos build, para fazer a construção da imagem, claro, se eu tiver aqui declarado aqui no compose que ele vai construir a imagem, passando aqui o "-build", eu consigo garantir a construção sempre que eu executo o up. Se ele já tiver construído, ele não vai executar ali o build. O docker-compose-down vai matar toda a minha stack. Ele vai remover todos os containers que estão em execução, que fazem parte do docker-compose, dessa minha coleção de containers que eu declarei no compose. Um ponto muito importante aqui é o lance dos containers órfãos.

**[01:43]** Se eu criar aqui mais um serviço, vamos botar aqui o nginx image nginx, só para a gente simular aqui a criação de mais um elemento e eu fizer aqui o up, ele vai criar os três containers, ele vai criar aqui os três containers que eu declarei, mas se eu remover aqui o container, eu posso aqui comentar ou então remover, eu vou deixar aqui comentado, se eu executar novamente o up, ele vai sinalizar, olha, eu tenho aqui containers que não estão mais declarados no seu projeto, nessa sua stack de criação de containers. E, putz, o que você vai fazer com ele?

**[02:28]** Você vai manter? Você vai remover? Caso você queira remover, executa aí, novamente, o up, menos d, com o builder ou não, e adiciona aqui a flag removeOffers, que vai remover os containers que não estão mais em referência no projeto então isso é muito importante senão você acaba tendo muitos containers ali que não fazem mais parte do seu projeto mas estão ainda ali em execução consumindo recurso além disso eu tenho alguns outros comandos bem interessantes como por exemplo exemplo, o docker-compose-ps, ele lista todos os containers que eu tenho em execução agora, que fazem parte só do meu docker-compose. Se eu executar aqui docker-container-ls, ele vai listar todos os containers que eu tenho em execução agora no meu ambiente. Como por exemplo, se eu vir aqui docker container run menos de nginx, eu vou criar aqui um container com o docker container ls e ele vai me listar os três containers.

**[03:36]** Agora, se eu executar o docker compose ps, ele só vai me mostrar os containers em execução que estão fazendo parte do meu compose. Ele vai me mostrar os containers em execução que estão fazendo parte do meu Compose. Ele vai me mostrar os exits também, mas você consegue visualizar só o que faz parte do seu Compose que você está utilizando. E junto também eu tenho o Docker Compose Logs. Esse cara vai mostrar todo o output dos seus containers vai mostrar ali todos os logs do seu container se você visualizar aqui você vai ver os logs tanto do postgree quanto do kubnews Fabrício putz eu tô vendo aqui dos dois containers ou dos três containers eu quero ver de um serviço específico, de um container específico. Não tem problema.

**[04:25]** Docker Compose Logs colocando o nome aqui do serviço, como por exemplo postgri, eu vou visualizar o log só desse container, do container do postgri. Então, Docker Compose Logs vai fazer você visualizar os logs de um container ou de mais de um container do seu docker-compose. Eu tenho também o docker-compose-exec. Aqui eu executo um comando num container do meu compose. Como, por exemplo, aqui, o kubemews. Eu quero executar, sei lá, um ls nele eu coloco aqui deixa eu ver aqui ah é kubnews sem underscore se eu executar aqui ó ele vai executar um comando ls vai me dar o output no caso aqui eu listei os diretórios ele vai me mostrar os arquivos que eu tenho no diretório que no caso é o meu workdir, o barra app. Além disso eu também tenho o docker compose build, que a gente já viu que ele vai executar o comando de build de todas as imagens que tem aqui especificado no compose para construir a imagem. Eu tenho também o docker push que vai enviar as imagens, op tenho também o docker push que vai enviar as imagens o docker compose push que vai enviar as imagens do docker hub ou pro registry que eu tiver utilizando aqui no caso deixa eu vou cancelar aqui o envio eu tenho também o docker compose pool onde-pool onde ele vai baixar as imagens que fazem parte do meu

**[06:09]** compose e aí dessa forma eu tenho muito mais eficiência na hora de dar o start do meu projeto que eu já vou ter as imagens ali na minha máquina então esses comandos são importantes para você revisar, treinar, porque vão te ajudar a ter mais produtividade e ter muito mais facilidade na hora de utilizar o Compose. Se você quiser ver o log apenas do seu projeto, você consegue utilizar o log. Se você quiser o start, mesma coisa com o PS. Cara, esses comandos te ajudam muito. Então exercita cada um deles.

---

← [Profiles](../m22-docker-compose/dp05-m22-a16-profiles.md) · [Quiz 10](../m23-quiz-10/dp05-m23-a01-quiz-10.md) →
