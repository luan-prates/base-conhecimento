---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Volumes e Bind-Mounts"
aula: 4
titulo: "Utilizando o parâmetro mount"
duracao: "03:52"
status: transcrita
conteudo_id: 14608
video_id: "d6b5b6be-e2e2-4eb1-88fb-f501b8d1f593"
temas: []
---

# Utilizando o parâmetro mount

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Volumes e Bind-Mounts](f402-m04-volumes-e-bind-mounts.md)

← [Fazendo nosso primeiro bind mount](../m04-volumes-e-bind-mounts/f402-m04-a03-fazendo-nosso-primeiro-bind-mount.md) · [Criando e inspecionando volumes](../m04-volumes-e-bind-mounts/f402-m04-a05-criando-e-inspecionando-volumes.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, a gente fez o nosso primeiro bind mount da forma mais simples possível e, na real, é a forma que eu utilizo, utilizando aqui o -V. Mas, se você quiser fazer de uma forma um pouco mais expressiva, passando mais detalhes, você pode fazer um caminho mais completo, porque o -V, inclusive, você monta tanto o bind mount quanto um volume. E aqui, nesse nosso caso, a gente tem o comando "-mount". Então, vamos fazer esse comando dessa vez.

(Deixa eu dar um docker ps. Deixa eu matar esse container: “docker rm -f", e esse cara aqui rodando. Agora eu vou fazer a mesma coisa que a gente fez naquela hora, mas eu vou fazer a montagem ali do nosso… usando o comando mount).

 Então: “docker run -d, - - rm – quando eu parar esse container, na realidade, eu nem preciso de - - rm, porque eu estou rodando ele de tached – -d - p 8080:80. E agora eu vou usar um - -mount e, aqui, que é o negócio: no - - mount eu vou colocar qual é o type que eu vou fazer e, nesse caso, é bind, não é um volume; eu vou colocar que é um bind, e eu vou colocar uma vírgula e vou colocar source, ou seja, onde está a fonte, onde eu vou ler do meu computador, qual é a pasta do meu computador, e aqui eu vou colocar o (pwd)/my_nginx_html. 

E, depois disso que eu fizer isso, eu vou colocar uma vírgula, vou colocar target, e aqui no target eu vou colocar o caminho do nginx, que é user, share, nginx, html. E, depois disso, eu vou passar o nome da minha imagem, que é o meu nginx.

*“src docker run -d - p 8080:80 - -mount type=bind,source=$(pwd)/my_nginx_html,target=/usr/share/nginx/html”*

Então, eu vou rodar aqui esse comando. Meu container está rodando, docker ps. E agora, eu vou dar um curl localhost:8080. E agora você vai ver que eu ainda estou conseguindo compartilhar a minha pasta do meu computador, mas perceba o quanto eu usei aqui de comando. Então, assim, se você quer fazer esse bind mount passando um monte de outras opções e tudo mais, você pode utilizar isso. Mas, na prática mesmo, nós desenvolvedores, você não vai querer escrever tudo isso. E eu vou mais longe. No dia a dia, você nem vai ficar criando um container assim na mão; você vai usar o Docker Compose.

Então, nesse caso, não é uma forma que, na minha opinião, eu recomendo para o dia a dia. Você vai ter que criar um container na mão fazendo bind e mount, usa o -V. Mas é importante constar nesse vídeo para não ficar incompleto, vamos dizer assim. É importante você ver isso, porque, eventualmente, você pode se debater com algum tutorial, ou alguém falando alguma coisa, ou você vendo alguma pessoa trabalhar assim, e você fala: "Do que esse cara está falando?" 

Portanto, é importante que você saiba que isso existe, mas, é aquela história, na prática, eu não vejo ninguém, assim, no dia a dia, principalmente para desenvolver. Nosso maior foco aqui do Docker é, óbvio, aprender Docker, e isso vai nos ajudar até trabalhar em produção, mas, dia a dia, eu não vejo isso. Então, esse vídeo é somente para constar o - - mount para você.

## Transcrição

**[00:00]** Bom pessoal, seguinte, no vídeo anterior a gente fez o nosso primeiro bind mount da forma mais simples possível e na real, é a forma que eu utilizo é utilizando aqui o menos V mas se você quiser fazer de uma forma um pouco mais expressiva passando mais detalhes você pode fazer um caminho mais completo porque o menos V, inclusive, você monta tanto o bind mount quanto um volume, né? E aqui, nesse nosso caso, a gente tem o comando "-mount". Então, vamos fazer esse cara aqui dessa vez. Deixa eu dar um docker pass, deixa eu matar esse container aqui, docker rm, "-f", e esse cara aqui rodando. Beleza. Agora, o que eu vou fazer?

**[00:45]** eu vou fazer a mesma coisa que a gente fez naquela hora mas eu vou fazer a montagem ali do nosso usando o comando mount então eu vou lá, docker run menos d menos menos rm quando eu parar esse container na realidade eu nem preciso menos menos rm porque eu estou rodando ele de tached menos d menos p 80 80 2.80 e agora eu vou usar um menos menos mount e aqui que é o negócio no menos menos mount eu vou colocar qual é o type que eu vou fazer e nesse caso é bind não é um volume eu vou colocar que é um bind, aí eu vou colocar uma vírgula e vou colocar source, ou seja, onde que tá a fonte, né? Onde que eu vou ler do meu computador, qual é a pasta do meu computador, e aqui eu vou colocar o o pwd barra, né?

**[01:42]** My enginex, é isso que eu chamei? mynginex.html, né? mynginex.html. E depois disso que eu fizer isso, eu vou colocar uma vírgula, vou colocar target, e aqui no target eu vou colocar o caminho do NGINX, que é user, share, Nginx, html. Legal? E depois disso, eu vou passar o nome da minha imagem, que é o meu nginx. Então, eu vou rodar aqui esse cara. Meu container está rodando, docker ps. E agora, o que eu vou fazer? Eu vou dar um curl localhost 2p8080. eu vou dar um curl localhost 8080 e agora você vai ver que eu estou ainda conseguindo compartilhar a minha pasta do meu computador mas perceba o quanto eu usei aqui de comando, então assim se você quer fazer esse bind mount passando um monte de outras opções e tudo mais, você pode utilizar isso, tá? Mas na prática mesmo, nós desenvolvedores, tá?

**[02:52]** Você não vai querer escrever tudo isso, tá? E eu vou mais longe. No dia a dia, você nem vai ficar criando um container assim na mão. Você vai usar o Docker Compose, tá? Então, nesse caso aí, tá? Não é uma forma que, na minha opinião, eu recomendo pro dia a dia, tá? Você vai ter que criar um container na mão fazendo bind e mount, usa o menos V, tá? Mas é importante pra constar nesse vídeo, pra não ficar algo incompleto, vamos dizer assim, é importante você ver isso, porque eventualmente você pode se debater com algum tutorial, ou alguém falando alguma coisa, ou você vendo alguma pessoa trabalhar assim, e você fala do que esse cara tá falando, né? Então, é importante que você saiba que isso existe, mas, né, é aquela pegada. Na prática, eu não vejo ninguém, assim, no dia a dia, principalmente pra desenvolver, né, nosso maior foco aqui do Docker, é óbvio, é aprender Docker, e isso vai nos ajudar até trabalhar em produção, mas dia a dia, eu não vejo isso aí, beleza? Então, somente esse vídeo pra constar o menos menos mount aí pra você.

---

← [Fazendo nosso primeiro bind mount](../m04-volumes-e-bind-mounts/f402-m04-a03-fazendo-nosso-primeiro-bind-mount.md) · [Criando e inspecionando volumes](../m04-volumes-e-bind-mounts/f402-m04-a05-criando-e-inspecionando-volumes.md) →
