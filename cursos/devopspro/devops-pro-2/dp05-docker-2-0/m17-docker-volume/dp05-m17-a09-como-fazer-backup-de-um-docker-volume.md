---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 9
titulo: "Como fazer backup de um Docker VOLUME"
duracao: "14:20"
status: transcrita
conteudo_id: 531
video_id: "3e5a1df3-9f3b-4007-9053-8967da8179b3"
temas: []
---

# Como fazer backup de um Docker VOLUME

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Usando o VOLUME no Dockerfile](../m17-docker-volume/dp05-m17-a08-usando-o-volume-no-dockerfile.md) · [Exemplo com Docker Volume](../m17-docker-volume/dp05-m17-a10-exemplo-com-docker-volume.md) →

## Conteúdo

```text
    > Documentação:
    https://docs.docker.com/storage/volumes/#back-up-restore-or-migrate-data-volumes
    >
```

## Transcrição

**[00:00]** Agora vamos fazer o seguinte, vamos imaginar um cenário aqui, tá? Eu estou aqui com os meus volumes. Na verdade, eu não tenho nenhum volume aqui porque eu já limpei aqui tudo. Não tem nada aqui, também não tenho nenhum container rodando. Eu só tenho aqui a imagem que eu acabei de criar com você, mapeando aqui o volume, opa, deixa eu abrir aqui, mapeando aqui o volume no Dockerfile, criando aqui um requisito para utilizar um volume no barra app. Mas vamos imaginar esse cenário aqui, eu estou rodando aqui um container, docker container run, menos it, utilizando aqui o exemplo volume.

**[00:51]** Essa imagem que eu acabei de criar, utilizando aqui esse docker file, rodando aqui um container. Eu não especifiquei aqui nenhum volume lá para o barra app, então ele vai criar aqui, utilizando o recurso de volume do Dockerfile, que está lá no metadado, e criou esse volume, e eu vou começar a trabalhar aqui com algumas informações e vou persistir aqui nesse diretório barra app vou colocar aqui teste vou botar aqui dentro de arquivo underscore importante ponto txt vou adicionar esse cara vou adicionar aqui sei lá exemplo dentro de um texto também um outro arquivo importante outro arquivo importante e aí o que acontece eu tenho aqui esses arquivos e de repente eu saí ali do meu container e o meu container foi encerrado eu já não estou mais utilizando e executei aqui o docker container ls-a o meu container está em modo exited eu utilizei, mas putz cara, eu esqueci de mapear aqui o volume nesse container eu estou aqui com um container criado ou melhor, com um volume aqui criado e eu preciso fazer backup desse cara. Aí você vai pensar, pô Fabrício, beleza, eu vou pegar aqui, vou copiar aqui

**[02:38]** o volume, vou executar aqui o docker inspect, verificar aqui, copiar e colar, certo? Cara, eu não recomendo que você faça isso. Como eu disse, esse diretório gerenciado pelo docker não é recomendado que você vá lá e mexa diretamente. Não mexer diretamente aqui no barra var, barra lib, barra docker. O conteúdo aqui é gerenciado pelo docker é interessante você saber onde tá mas eu recomendo que você não manipule diretamente esse diretório e aí você vai me perguntar por Fabrício mas aí como é que eu vou fazer o backup desse cara putz eu preciso dessas informações tem um recurso aqui onde você pode criar um outro container para fazer para fazer o backup desse volume utilizando o volumes from que vai mapear todos os volumes de um container específico. Pô Fabrício, como assim? Você vai ver aqui comigo, vamos lá. Cola aqui. Vamos pegar aqui o id do container docker container ls,a ls menos a porque ele está em exited essa técnica que eu vou te mostrar aqui também funciona se o container estiver em execução você só tem que tomar cuidado com a leitura escrita porque ele vai estar lendo e escrevendo também naquele exato momento então você pode ter problema de concorrência, toma cuidado com isso então agora o que eu vou fazer com a id desse contém eu vou criar um outro contém que vai pegar esse diretório que foi mapeado no volume no caso aqui o barra f e vai fazer um backup aqui na minha máquina como eu vou fazer isso eu vou executar que docker

**[04:20]** container um certo e aí eu vou utilizar aqui o recurso no docker que é o volumes from e aí eu vou colocar o id aqui do container que eu fiz ali a execução e utilizei o volume o que esse cara aqui faz? ele mapeia todos os volumes desse container nesse container aqui que eu vou criar. Então, putz, eu quero mapear o barra app nesse container que eu estou executando aqui agora, que eu vou executar. O volumes from vai fazer isso automaticamente, beleza? Então, eu vou executar aqui o docker container run volumes from, colocando aqui o id do container. Vou colocar aqui um rm porque eu quero executar esse container e assim que ele for encerrado, já faço a exclusão.

**[05:14]** Não vou querer manter esse container porque ele só vai fazer o backup. E aí eu vou fazer o seguinte, eu já tenho aqui mapeado o barra app, que o diretório que é o volume que eu quero fazer o backup só que agora eu preciso também mapear um volume onde eu vou armazenar esse backup no caso aqui esse cara ele é um volume gerenciado pelo dock mas eu quero colocar o backup direto aqui em um diretório da minha máquina, eu quero criar um ponto tar, quero zipar esse car, quero compactar ele e colocar num diretório na minha máquina mesmo, para eu poder ter o backup aqui então o que eu vou fazer? Eu vou mapear um volume aqui em um diretório, utilizando o bind mount, certo?

**[06:04]** Eu poderia colocar aqui com o mount, colocando o type do tipo bind e fazendo aqui todo o processo, colocando o source e o target, mas vou fazer da forma mais simples, passando aqui o "-v", então coloco aqui o "-v", eu vou colocar no meu diretório corrente mesmo aqui, deixa eu mesmo aqui, deixa eu copiar aqui o comando, se eu estou aqui em um outro terminal, vou botar aqui no barra aula, certo? Docker container run, volume strong, rm, menos menos rm, passar aqui o volume, e aí eu vou colocar aqui o pwd porque eu quero pegar aqui o diretório corrente aqui o barra aula colocar o arquivo compactado o tá é nesse diretório aqui certo e aí eu vou mapear e vou criar um diretório lá no dentro do container pra poder trabalhar com esse backup. Vou botar aqui barra backup mesmo, tá?

**[07:07]** Dessa forma aqui, tão simples quanto isso. E aí, depois que eu especificar aqui o volume, onde eu quero armazenar o backup, eu preciso especificar a imagem que eu vou utilizar aqui para esse container. No caso, vou utilizar o Ubuntu mesmo, só quero fazer aqui a execução do backup e aqui eu poderia colocar a tag, seguindo boas práticas, vou até colocar aqui quero utilizar a 2204, Ubuntu 2204 poderia utilizar o latest aqui, não ia fazer diferença nenhuma, mas vamos seguir boas práticas colocar a tag para ficar certinho. E aí agora eu vou executar o comando de backup utilizando o comando tar csv pegando aqui é especificando aqui o diretório e o arquivo que eu vou criar o arquivo tar no caso eu vou armazenar em backup, né? E vou botar aqui o nome de backup vol, certo?

**[08:09]** Vol.tar. Eu vou executar a compactação do diretório e vou armazenar no backup, backup vol. Lembrando, né, que a pasta backup, diretório backup, eu fiz aqui um bind mount pro meu diretório corrente, aqui pro barra aula, diretório aqui eu fiz aqui um bind e mount para o meu diretório corrente aqui para o barra aula diretório aqui da minha máquina local então ele vai pegar e vai armazenar esse tá na minha máquina local aqui no diretório que a gente tá e aí eu dou um espaço aqui e vou botar o barra app que vai ser na o diretório onde está mapeado o volume e eu vou fazer backup. Se eu executar esse cara, ele vai pegar a imagem que eu estou utilizando para criar o container e aqui ele vai executar o comando, fez aqui o backup.

**[09:00]** Então agora se eu der um ls, eu tenho aqui o backup vol, eu tenho aqui o arquivo tá já mapeado aqui o melhor ele aqui já compactado com tudo que tinha lá no barra ep então eu aqui no caso eu tô utilizando o wsl tô utilizando o linux junto no windows utilizando o Windows Subsystem Linux. Então, eu posso abrir aqui o Explorer, meu diretório corrente. E aqui, eu posso abrir o arquivo, o arquivo está, e abrir aqui, está lá, o barra app com os dois arquivos. Teste, e aqui, exemplo, igualzinho eu fiz antes então eu posso inclusive fazer o seguinte eu posso agora que eu tenho na esse backup eu posso criar um outro volume utilizando aqui o docker volume create botando aqui novo volume, certo? Criando esse cara opa, docker volume ls, aqui ó, utilizando aqui o volume gerenciado, nomeado direitinho, não utilizando essa geração aqui randômica que ele fez porque eu não mapeei o volume corretamente, e agora eu posso vir aqui e restaurar esse arquivo tar dentro desse novo volume, dentro desse volume agora que eu criei, fazendo aqui, já criei o volume e executando docker contain run, aí eu mapeio aqui o "-v", utilizando aqui o "-v", eu vou mapear novamente esse meu diretório corrente,

**[10:46]** com o pwd, porque eu preciso do arquivo estar lá no meu container, e aí eu coloco aqui novamente o barra backup, dessa forma aqui, e aí eu agora coloco o "-v", porque eu preciso mapear agora esse volume novo aqui também no container que eu vou restaurar eu preciso mapear esse cara e aí eu vou colocar aqui no caso novo volume e aí eu coloco aqui no barra f também igual fiz antes e agora eu executo aqui na primeiro botando aqui a imagem, 22.04, e agora eu coloco também o arquivo tar, mas agora restaurando, xvf, colocando aqui barra backup, barra backup, barra backup, opa, cadê aqui?

**[11:46]** backup cadê, qual foi o nome do arquivo? backup vol backup underscore vol ponto tá, dessa forma aqui e aí ele vai restaurar lá no lá no diretório barra app executo, vamos verrio barra app. Executo, vamos ver lá, barra app, arquivo importante, certo? Se eu verificar aqui no volume, no novo volume, pegando aqui com inspect, aqui eu só vou realmente verificar, eu não vou mexer no diretório. Se eu executar aqui docker inspect, passando aqui o nome do volume, pegando esse carinha aqui, se eu der um ls tem que estar aqui com o root, né? ls deixa eu botar aqui, olha lá, arquivo importante.txt, outro arquivo importante.txt se eu vir aqui e executar docker container run, usando aqui "-v novo underscore volume", botando aqui o barra f botar aqui o barra f novamente e botar aqui, ó, ubuntu 22.04 barra F novamente e botar aqui, ó, Ubuntu 22.04 barra bin barra bash, criando aqui um novo container, mapeando aqui o volume e executar.

**[13:14]** Se eu der um ls, opa, ah, esqueci aqui, ó, aí, ó, esqueci, faz certo que dá certo. Esqueci de botar aqui o "-it", para entrar em modo interativo. Aqui, ó. Agora sim. Entrei em modo interativo. Beleza. Se eu der um "-ls", está lá o barra app. Se eu entrar aqui no diretório app e der um "-ls", está lá o arquivo. Os dois arquivos funcionando aqui corretamente. Eu consegui fazer o backup do volume e depois restaurar. Seguindo aqui justamente a prática recomendada pela própria Docker. Inclusive eu vou fazer o seguinte. Eu vou colocar o link na documentação onde ele explica esse processo de backup.

**[14:01]** Para você dar uma olhada aí também aqui embaixo no vídeo. Mas se você quiser fazer backup de um volume gerenciado pelo Docker, você vai fazer dessa maneira. Você não vai acessar diretamente o diretório VAR lá do Docker, certo? Faz dessa forma aqui.

---

← [Usando o VOLUME no Dockerfile](../m17-docker-volume/dp05-m17-a08-usando-o-volume-no-dockerfile.md) · [Exemplo com Docker Volume](../m17-docker-volume/dp05-m17-a10-exemplo-com-docker-volume.md) →
