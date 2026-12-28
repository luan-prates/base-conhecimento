---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 4
titulo: "Docker Compose"
duracao: "08:37"
status: transcrita
conteudo_id: 8282
video_id: "48af20b6-e597-4b91-9d8b-29e162531b96"
temas: []
---

# Docker Compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Modelos Deployment](../m03-kong-api-gateway/f307-m03-a03-modelos-deployment.md) · [Konga](../m03-kong-api-gateway/f307-m03-a05-konga.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente já viu bastante coisa sobre o Clong, o que ele faz, como que a gente faz para fazer o deployment dele, agora é a hora de a gente pôr a mão na massa. A primeira parte importante é que a gente vai precisar de duas ferramentinhas aqui para a gente trabalhar com o Clong. A primeira é a Docker, que eu acredito que vocês viram durante o curso, então é uma ferramenta ali que permite você rodar com containers, e a segunda ferramenta é a Docker Compose, que permite que você rode mais de um container e organize mais de um container em uma stack, em uma espécie de stack. Então a gente vai trabalhar com essas duas ferramentas. Então vamos entender um pouco como a gente vai configurar o nosso Docker Compose.

**[00:50]** Aqui o Docker Compose, como a gente falou, é uma ferramenta que busca tentar agrupar containers e dar as características de stack dos nossos containers. Então aqui são algumas configurações relacionadas à rede, eu preferi aqui nesse caso usar uma rede do Clong, então eu criei uma Clong FC aqui, uma rede nossa, e a gente vai abaixar todos os nossos containers nessa rede. Aqui tem um volume para o banco de dados, para o Postgre, não é tão importante que você entenda profundamente isso agora, mas vamos lá começar a entender os nossos serviços. Então vamos lá. A primeira coisa que a gente está definindo aqui, a gente está usando um modelo de Clong que utiliza o banco de dados.

**[01:43]** Então aqui as configurações vão ficar persistidas no banco de dados que é o Postgre. Então tem algumas informações sobre a imagem, o nome da imagem, algumas condições de deployment, qual a rede que ele está taxada, invariably possible user, possible password, e as promoções do github check. É importante salientar, isso é um ambiente de desenvolvimento, então por isso essas variáveis estão abertas aqui, em ambiente produtivo não faça isso, não utilize o 12factorapps lá, que fala como guardar, por exemplo, uma das informações é tratado, é configurações no ambiente, então os variáveis do ambiente e tudo mais. Aqui é a própria process de deployment.

**[02:29]** Então está aqui o usuar a senha e o banco, aqui algumas condições de health check para ver se o container está ok, então estou fazendo uma configuração. Esse segundo container, o cong-migration-bootstrap, ele é de uma imagem customizada, eu criei uma imagem customizada do cong, daqui a pouco a gente vai ver ela, e porque eu criei uma imagem do cong é para adicionar alguns plugins que não estão na imagem base do cong, eu coloquei mais alguns plugins, a gente vai ver daqui a pouco o Dockerfile dessa imagem. Então aqui é o momento que, é as migrations, é o momento que o container vai subir, executar uma pré-configuração, subir as tabelas do cong, por exemplo, é um mockdata, o cong vai guardar a informação antes de a gente definir as tabelas.

**[03:26]** Então aqui são as migrations de criação de tabelas, então ele está na mesma rede do cong-fc, ele depende do cong-database, eu coloquei ele aqui, isso não garante na verdade que esse container vai esperar esse container subir, isso não garante, mas pelo menos a gente está falando que eu vou iniciar o cong-migration-bootstrap depois do cong-database, então a gente tem mais chances aqui. Algumas variáveis, de novo, a mesma ideia, tomem cuidado, ambiente de desenvolvimento, então por isso está aberto aqui, ambiente produtivo, sempre use secrets, e o comando que ele vai executar, que é migration-bootstrap, para começar o cong, então essa migration vai criar as tabelas, essa segunda migration vai preencher alguns dados padrões, então de novo a minha imagem customizada, restart policy, depende do banco, algumas variáveis e coloque migrations para subir algumas tabelas, então esses dois containers aqui, algumas informações da tabela, então aqui esses dois containers, na verdade, eles vão nascer, executar o que eles precisam executar e cair, ele não fica rodando, beleza, e agora aqui, o mais importante, o objeto do nosso curso aqui, do nosso modo, é o cong, que tem uma imagem customizada, aqui eu coloquei que ele depende do cong-database, ele também depende, e é uma série de configurações aqui, de logs, onde ele vai colocar os logs, quais portas a parte administrativa vai subir, que é na 8001, isso é importante, daqui a pouco,

**[05:13]** então eu estou falando para ele subir na porta 8001 a administrativa, http e 844 para https com ssl, qual é a porta administrativa, eu estou informando aqui, a porta administrativa com ssl e uma parte aqui do plugin que a gente vai ver daqui a pouco, aqui eu expulso as portas, para a gente poder trabalhar, então no porto 8080 vai subir o cong, que é o próprio, na porta 843 vai subir a porta https do cong, aqui não é a administrativa, aqui é a porta do application, e aqui embaixo são as portas administrativas, 844, eu fiz aqui um health também, para bater na porta 8000, para ver se está tudo certo, esses caras aqui, são aplicações REST, que tem um API REST, também é uma imagem customizada aqui minha, essas aplicações, elas tem uma API REST em determinado endpoint, e por que a gente precisa disso?

**[06:16]** Porque a gente vai rodar containers, e nesses containers aqui, tem as APIs REST, para a gente fazer a ideia do API Gateway, então player, check on sheet, match e batch, são serviços ali, que expõe uma API REST, para a gente proteger ela, colocar algumas práticas dela, e fazer a configuração do API Gateway, usando esses serviços aqui. Outra parte aqui, é o Postgres, outro Postgres na verdade, para o Kikloke, que é uma implementação do PnegConnect, então aqui um monte de dados do Kikloke, o Kikloke, a gente vai ver mais pra frente, porque o Kikloke é importante desse Kikloke, e como que a gente pode usar o Kong, mais o Kikloke, e aqui é o Conga, o Conga API Gateway, ele tem algumas maneiras de você administrar, e uma delas, eu estou no projeto Open Source, chamado Conga, que é o objeto da nossa próxima aula, a gente vai ver um pouco sobre o Conga, daqui a pouco.

**[07:18]** Então, esse é o Docker Compose, que a gente vai rodar, para subir a nossa stack. Uma parte importante que eu falei aqui, sobre o Dockerfile, que eu criei uma imagem customizada, eu usei a imagem base do Conga, e fiz a instalação de três plugins aqui, Conga ETC, Conga JSWT e depois voltei para o usuário Conga, então essa é a imagem base que a gente vai utilizar. Claro, mas por que você criou uma imagem base e não usou a imagem base? Porque eu decidi que a gente vai precisar instalar esses três plugins, daqui a pouco a gente vai ver também como habilitar eles, como fazer eles funcionarem, então por isso que eu optei por criar uma imagem customizada para já adicionar esses três plugins.

**[08:11]** Então, eu acho que isso é o Docker Compose, as informações que a gente vai utilizar, então eu acho que agora vamos um pouco ver, na próxima aula, a gente vai ver do Conga. Então, até lá pessoal, e na próxima aula a gente vai colocar em prática as configurações, tudo mais do Conga Usando o Conga. Até lá pessoal.

---

← [Modelos Deployment](../m03-kong-api-gateway/f307-m03-a03-modelos-deployment.md) · [Konga](../m03-kong-api-gateway/f307-m03-a05-konga.md) →
