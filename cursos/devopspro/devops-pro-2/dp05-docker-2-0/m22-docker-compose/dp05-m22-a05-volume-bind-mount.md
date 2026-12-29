---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 5
titulo: "Volume Bind Mount"
duracao: "06:21"
status: transcrita
conteudo_id: 555
video_id: "a1fe4d15-9f48-4d78-aca3-f8c0a45ad463"
temas: []
---

# Volume Bind Mount

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Variáveis de Ambiente](../m22-docker-compose/dp05-m22-a04-variaveis-de-ambiente.md) · [Docker Volume](../m22-docker-compose/dp05-m22-a06-docker-volume.md) →

## Transcrição

**[00:00]** Show de bola! Então a gente já deu aqui o primeiro passo criando o PostgreSQL, especificando as variáveis de ambiente para a gente montar ali a nossa stack do Kubinil totalmente em containers, só que agora utilizando o Docker Compose. O próximo passo aqui é garantir que eu não vou perder as informações do banco de dados. Então eu preciso aqui utilizar volume. então preciso aqui utilizar volume e para você trabalhar com volume no compose você pode utilizar o volume bind mount onde eu mapeio ali o diretório da minha máquina local com o diretório do container ou utilizar o docker volume onde eu crio ali um volume e mapeio no diretório do container sendo que esse cara vai ser gerenciado pelo Docker. Da mesma forma que eu fiz com o Docker container run, eu posso fazer aqui também. Eu vou mostrar as duas formas e aí você escolhe qual que você vai utilizar. Eu, no caso aqui, vou então começar declarando a minha lista de volumes que vão ser mapeadas no container. Então então junto aqui ó com os campos de imagem porta e ambiente eu preciso colocar o volume aqui junto na declaração do container que o volume ele é direcionado por container então putz eu tenho aqui um outro container rodando aqui que vou precisar mapear volume.

**[01:25]** Você vai fazer a mesma coisa nele. Então, esse cara aqui é por container, certo? Bom, vamos começar aqui com o volume do tipo bind mount. E para fazer isso aqui no Compose, para declarar um volume do tipo bind mount, eu preciso colocar aqui qual é o caminho desse diretório que eu vou utilizar da minha máquina. Eu posso colocar o caminho completo ou o caminho relativo. Eu poderia, por exemplo, vir aqui, deixa eu ver aqui, colocar aqui um pwd, opa, pwd, pegar esse cara aqui, certo? Colocar aqui e ó, e botar, ó, postgri underscore vol, colocando aqui o meu diretório completo pra, o meu caminho completo aqui pro diretório postgri vol, né, vai ter uma pasta aqui, postgri vol, pra mapear com o diretório do container.

**[02:23]** Eu vou fazer aqui dessa forma e depois eu troco para você ver que vai ser o mesmo resultado. Deixa eu mostrar aqui. Barra var, barra lib, barra postgri sql, barra data. Dessa forma aqui. Declarei. E olha só que legal. Eu tenho aqui o meu container rodando, container ls meu container está rodando, e se eu quisesse aplicar novamente com volume, mapeado o container, eu teria que fazer da forma que eu fiz antes, removendo o container com docker container rm criando um novo com docker container rm, criando ali um novo com docker container run, mas aqui não, eu simplesmente alterei aqui o meu compose coloquei o volume e agora eu vou vir aqui, docker compose up menos d executa lá, ele vai lá e recria o container pra mim ele vê, olha, putz, esse cara aqui foi alterado, adicionou aqui esse mapeamento, ele vai lá e estarta um novo container, ele recria para mim.

**[03:35]** Se eu vir aqui, doc container ls, está aqui, ele foi e mapeou para mim aqui um novo container, há 17 segundos atrás e agora se eu olhar aqui ó diretório postgrivol criado se eu vir aqui dá um cria vou botar aqui como sudo rs postgrivol ele criou os diretórios lá dentro tá persist persistindo as informações. Agora se eu vir aqui no debiver, deixa eu atualizar aqui, se eu vir aqui, olha lá, kubnews, beleza, está aqui tabela, eu vou criar uma nova tabela aqui, depois eu removo, não tem problema, vou criar aqui uma nova coluna, beleza, vou salvar esse cara, aplicar, beleza, aqui ó, criou, se eu vir aqui agora, ó, docker container rs, matar esse container aqui, docker container rm, ah, vai ser, vai dar certo, né, passar aqui o f, beleza, ó, matei, mas se eu vir aqui agora e botar um up antes vamos ver aqui né não sei se caiu provavelmente aqui já não vai ter mais o contato já não tem a conexão se eu rodar aqui de novo beleza ok dou um ok aqui olha lá cubnews esquema tabela está minha tabela aqui é ainda criado então dessa forma eu tenho aqui agora os dados persistidos e não perco nada porque tá tudo aqui porque eu tô utilizando o volume aqui no caso do tipo bind mount agora vamos ver como fazer

**[05:29]** isso só que agora com o volume gerenciado pelo doc ah mas tem um detalhe antes da gente encerrar vamos fazer o seguinte eu vou mudar aqui ao invés de utilizar o caminho é absoluto eu vou utilizar aqui o relativo não vou mudar aqui e vou botar ó só avisando que o diretório que eu vou utilizar aqui da minha máquina local vai ser a pasta postgrivol que tá aqui no diretório corrente aqui do compose e você vai ver que cara não vai fazer diferença ele vai rodar aqui ó ó salvei ele beleza lá interpreta aqui é o mesmo diretório então tanto faz se você utilizar o caminho relativo quanto o absoluto beleza agora sim vamos ver como é que funciona o docker compose com o docker volume gerenciado pelo docker

---

← [Variáveis de Ambiente](../m22-docker-compose/dp05-m22-a04-variaveis-de-ambiente.md) · [Docker Volume](../m22-docker-compose/dp05-m22-a06-docker-volume.md) →
