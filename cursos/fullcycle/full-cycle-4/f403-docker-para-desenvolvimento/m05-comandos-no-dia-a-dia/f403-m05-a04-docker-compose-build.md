---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 4
titulo: "Docker compose build"
duracao: "01:57"
status: transcrita
conteudo_id: 14705
video_id: "ad9e0f50-6755-411c-9104-2919b628add2"
temas: []
---

# Docker compose build

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Docker compose run](../m05-comandos-no-dia-a-dia/f403-m05-a03-docker-compose-run.md) · [Logando no container com usuário root](../m05-comandos-no-dia-a-dia/f403-m05-a05-logando-no-container-com-usuario-root.md) →

## Transcrição revisada pela plataforma

Continuamos a seguir aqui no nosso curso de Docker para desenvolvimento. Como o comando run que nós vimos ali, que é bem eficiente para poder rodar um container direto, nós temos também o próprio build ali no Docker Compose para poder fazer o build.

Não necessariamente você precisa fazer o docker build apontando para o Dockerfile. Você pode usar o próprio Docker Compose. Então, se eu fizer um docker compose apontando -f build, ele não vai executar os containers, só vai fazer o build das imagens.

No caso aqui, ele vai mostrar porque as outras imagens aqui ele não vai ter que mexer, ele só vai mostrar mesmo do web1. Mas, mesmo assim, eu consigo fazer o build apenas do web1, se eu quiser. Aqui eu só faço dele.

Se eu quiser fazer do banco de dados, não vai mostrar nada, porque inclusive o banco não tem nem build, ele já pega a imagem. Então, eu posso passar mais de uma, inclusive, aqui se eu quiser. Ah, eu quero fazer do web1 e do db. E ele faz de múltiplos aqui ao mesmo tempo.

E nós temos muitas outras opções. Às vezes você quer forçar com que ele não trabalhe com cache, aí ele vai fazer tudo de novo, enfim. Posso passar aqueles argumentos que nós já falamos aqui durante o curso também. O -q aqui, o quiet, ele não mostra nada.

Só que, às vezes, isso aqui serve muito para ferramentas que fazem build ali internamente e, para não ter nada no stdout, elas colocam dessa forma, enfim. E você pode fazer build também com as dependências.

Isso aqui é muito útil quando, às vezes, você está mexendo e você não quer fazer um docker build utilizando o próprio Docker. Você quer utilizar o docker compose.

Então, vamos seguir na nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, beleza? Continuamos a sair aqui do nosso curso de Docker para desenvolvimento. Como o comando run que nós vimos ali que é bem eficiente para poder rodar um container direto, nós temos também o próprio build ali no Docker Compose para poder fazer o build. Não necessariamente você precisa fazer o Docker build apontando para o Dockerfile. Você pode usar o próprio Docker Compose. Então, se eu fizer um Docker Compose que é apontando menos f build ele não vai executar os containers só vai fazer o build das imagens no caso aqui ele vai mostrar porque as outras imagens aqui ele vai ter que mexer ele só vai mostrar mesmo do web1 mas mesmo assim eu consigo fazer o build apenas do web1 se eu quiser.

**[00:47]** Aqui eu só faço dele. Se eu quiser fazer do banco de dados, aí não vai mostrar nada. Porque inclusive o banco não tem nem build, ele já pega a imagem. Então eu posso passar mais de uma, inclusive, aqui se eu quiser. Ah, eu quero fazer do Web1 e do DB. Aí ele faz de múltipl, aqui se eu quiser. Ah, eu quero fazer do web1 e do db. Aí ele faz de múltiplos aqui ao mesmo tempo. E aí nós temos muitas outras opções. Às vezes você quer forçar com que ele não trabalhe com cache, aí ele vai fazer tudo de novo, enfim. Posso passar aqueles argumentos que nós já falamos aqui durante o curso também. O menos que aqui o quiet, ele não mostra nada, né? Só que às vezes fazer... Isso aqui serve muito para ferramentas que fazem build ali internamente e para não ter nada no stdout, elas colocam dessa forma, enfim.

**[01:39]** E aí você pode fazer build também com as dependências. Isso aqui é muito útil quando as vezes você tá mexendo e você não quer fazer um docker build utilizando o próprio dock, né você quer utilizar o docker compose show de bola pessoal, então vamos seguir na nossa saga é isso aí e até a próxima

---

← [Docker compose run](../m05-comandos-no-dia-a-dia/f403-m05-a03-docker-compose-run.md) · [Logando no container com usuário root](../m05-comandos-no-dia-a-dia/f403-m05-a05-logando-no-container-com-usuario-root.md) →
