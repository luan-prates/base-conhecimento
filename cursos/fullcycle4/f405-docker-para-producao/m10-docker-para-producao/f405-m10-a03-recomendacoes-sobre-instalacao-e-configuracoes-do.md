---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 3
titulo: "Recomendações sobre instalação e configurações do Docker em produção"
duracao: "03:14"
status: transcrita
conteudo_id: 16891
video_id: "9f29d1b2-e93c-4958-a494-d0ef5572cc95"
temas: []
---

# Recomendações sobre instalação e configurações do Docker em produção

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Pontos importantes ao montar o Docker Compose de produção](../m10-docker-para-producao/f405-m10-a02-pontos-importantes-ao-montar-o-docker-compose-de.md) · [Arquitetura do projeto que usaremos com Docker Compose](../m10-docker-para-producao/f405-m10-a04-arquitetura-do-projeto-que-usaremos-com-docker.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos conversar sobre algumas boas práticas de usar o Docker em produção. Instalá-lo, configurá-lo num servidor é diferente do que usá-lo na sua máquina, porque você não tem muitas preocupações com segurança, ainda mais usando um Docker Desktop, aí que você não tem preocupação nenhuma, apesar de estarmos usando uma virtual machine. Mas em produção, nós devemos tomar cuidado porque existem algumas vertentes de ataques que podem acontecer, e o ataque pode tomar controle do Docker Daemon, e se alguém tomar esse controle, pode fazer qualquer coisa com o Docker, subir containers de forma indiscriminada, até mesmo afetar um build injetando algum código malicioso. Você, às vezes, pode fazer builds na sua própria máquina de produção por algum motivo, E aí, se você não toma os devidos cuidados, alguém adiciona um código malicioso que vai rodar junto com os seus containers. Aqui na parte de documentação da Docker, no docs.engine.security, temos a parte de security com várias recomendações. Eu vou deixar isso como referência, porque aqui é falado alguns pilares sobre os containers, para que nós entendamos o que é necessário preocupar, mas eu vou focar aqui na parte de rootless mode. Nós devemos instalar o Docker em produção usando esse modo, dificultando o acesso ao daemon por qualquer tipo de usuário. Porque numa instalação padrão, o docker fica no root, então é facilmente controlável por qualquer um. Você pode iniciar containers, derrubar containers, fazer builds, fazer qualquer coisa com o docker. Com o modo rootless, não.

**[02:02]** Quando você termina de instalar o contexto vai ter ali o rootless e para poder fazer qualquer coisa administrativa é necessário escalar privilégio. Então você tem a proteção de rodar com o usuário que não tem todos os privilégios na máquina. Aqui nós temos também algumas coisas sobre antivírus, sobre AppArmor que nós já falamos aqui no curso. Contact Trust, isso aqui não precisa ver porque já ficou obsoleto, nós já conversamos sobre isso. Você pode usar como eu já tinha falado aqui no curso e tem outras informações também relevantes sobre como proteger o seu socket. Enfim, dê uma olhada nisso aqui se você quiser de fato fazer uma boa configuração e mitigar, nós não falamos em proteção 100% que essa não existe, mas mitigar ataques que poderiam acontecer. Às vezes o seu software é tão pequeno e tem tanto pouco risco que você fala assim não vou fazer mas às vezes aquela brecha pequena é a brecha que vai ser explorada então fica aqui essas referências

---

← [Pontos importantes ao montar o Docker Compose de produção](../m10-docker-para-producao/f405-m10-a02-pontos-importantes-ao-montar-o-docker-compose-de.md) · [Arquitetura do projeto que usaremos com Docker Compose](../m10-docker-para-producao/f405-m10-a04-arquitetura-do-projeto-que-usaremos-com-docker.md) →
