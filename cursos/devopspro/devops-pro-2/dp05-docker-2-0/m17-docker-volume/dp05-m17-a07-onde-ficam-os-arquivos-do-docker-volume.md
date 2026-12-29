---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 7
titulo: "Onde ficam os arquivos do Docker volume?"
duracao: "03:11"
status: transcrita
conteudo_id: 529
video_id: "2203f919-be75-4012-845a-508e276f3859"
temas: []
---

# Onde ficam os arquivos do Docker volume?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Docker Volume](../m17-docker-volume/dp05-m17-a06-docker-volume.md) · [Usando o VOLUME no Dockerfile](../m17-docker-volume/dp05-m17-a08-usando-o-volume-no-dockerfile.md) →

## Transcrição

**[00:00]** Mas aí, legal, pô, criei aqui, consegui criar um container, mapeando o volume, guardando lá o meu arquivo. Show de bola. Mas, Fabrício, afinal de contas, onde é que fica esse volume? Se eu vir aqui, deixa eu limpar aqui, dar um exit e limpar aqui o meu terminal. terminal se eu vir aqui em docker container não docker volume ls pegar aqui o nome do meu volume e executar o docker volume inspect para verificar aqui o meu volume olha só que interessante eu tenho diversas informações do meu volume eu tenho um momento que ele foi criado, o driver, que no caso aqui é local, estou trabalhando com volume local, labels, caso tenha, no caso aqui eu não coloquei label nenhuma, mas eu tenho aqui o nome, as opções, escopo, e eu tenho aqui um multi-point.

**[00:59]** Esse diretório aqui, onde se encontra o meu, esse diretório aqui onde se encontra o meu diretório aqui onde ele me mostra aqui no inspect se eu pegar esse diretório aqui e der um ls esse cara é o diretório onde está aí o meu volume você botar aqui no caso tem que botar um sudo na ls seu executar aqui ó eu consigo ver o meu arquivo é importante o seguinte esse carinha aqui o mal te impõe ele tá me mostrando esse diretório porque eu tô trabalhando com o docker rodando no linux no docker desktop e no mac é diferente porque ele tá trabalhando com virtualização e tal então ele fica num lugar diferente ok mas quando eu trabalho com linux na forma nativa ele aparece aqui no mountain point e eu posso ver aqui, por exemplo, também e executar um sudo cat, aqui direto no meu arquivo, teste.txt e acessar aqui direto o arquivo.

**[02:17]** Mas é importante o seguinte, por mais que esteja aqui, você consiga acessar o volume pelo diretório lá do mounting point, no inspect do volume, cara, eu recomendo que você não faça isso. Porque o objetivo do volume sendo criado pelo Docker, criando ali, utilizando a linha de comando do Docker e fazendo o processo de criação todo pelo Docker, é que você não tem acesso, é que ele seja gerenciado ali pelo Docker para você não ter os mesmos problemas que você tem ali com o bind então eu recomendo que você não faça ali o acesso direto ah Fabrício mas se eu quiser fazer um backup e tal do meu volume calma eu vou mostrar aqui para você uma forma de fazer isso mas cara não acessa direto não vai utilizando gciado, conforme eu vou te mostrar depois.

**[03:06]** Não vai direto no multi-point, mas é legal você saber onde é que ele se encontra.

---

← [Docker Volume](../m17-docker-volume/dp05-m17-a06-docker-volume.md) · [Usando o VOLUME no Dockerfile](../m17-docker-volume/dp05-m17-a08-usando-o-volume-no-dockerfile.md) →
