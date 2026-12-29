---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Registry"
aula: 3
titulo: "Sua imagem com o nome certo"
duracao: "07:40"
status: transcrita
conteudo_id: 503
video_id: "e25552a4-0f40-45b5-8fc8-b34acebed0da"
temas: []
---

# Sua imagem com o nome certo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Registry](dp05-m11-docker-registry.md)

← [Docker Hub](../m11-docker-registry/dp05-m11-a02-docker-hub.md) · [Renomear imagens com Docker Tag](../m11-docker-registry/dp05-m11-a04-renomear-imagens-com-docker-tag.md) →

## Transcrição

**[00:00]** Depois que você fizer o cadastro aqui no Docker Hub, o próximo passo para subir a nossa imagem aqui corretamente para o Docker Hub é colocar na nomenclatura correta. O que acontece? Para você trabalhar com imagens Docker em repositórios, a sua imagem tem que ter um nome padrão, tem que seguir uma padronização. ali um nome padrão, tem que seguir uma padronização. Se a gente voltar aqui no terminal e instalar utilizando aqui o docker image ls eu botei aqui a minha imagem, a conversão temperatura docker file, que foi ali a imagem que a gente criou. Aqui eu já tenho a tag latest que está aqui sendo utilizada tenho aqui o image id e tem aqui o momento que há quanto tempo que ela foi criada e o tamanho só que que que rola se eu utilizar esse nome aqui simplesmente e tentar subir para o repositório, eu não vou conseguir. Porque no momento em que eu mandar enviar essa imagem para o repositório, para o meu Docker Hub, ele não vai saber qual é o repositório, quem é o proprietário, não vai saber para onde enviar essa imagem aqui.

**[01:20]** Então, é importante seguir um padrão de nomenclatura. E o padrão segue esse formato aqui. A primeira coisa que eu tenho que especificar na minha imagem é o owner. Quem é o proprietário dessa imagem? É quem pertence a essa imagem Docker que eu estou querendo subir lá para o repositório, para o Docker Hub. E como é que eu defino o owner, o proprietário e a proprietária dessa imagem? Definindo o namespace na imagem. Então, a primeira coisa que eu tenho que especificar na imagem é o namespace, que é a quem pertence essa imagem. A gente já sabe que o namespace ele é definido aqui com o id do usuário da usuária ou a organização que ele pertence então aqui no meu caso eu poderia utilizar Fabrício Veronese Kubedev ou jornada kubernetes no meu caso aqui eu vou colocar o meu nome de usuário mesmo que vai ser Fabrício Veronese, certo?

**[02:32]** Então, definir aqui o namespace, vou definir agora o repositório, né? Qual vai ser o repositório que eu vou utilizar para essa imagem? Normalmente, você vai utilizar como nome do repositório o nome do projeto, o nome do micros do micro serviço o objetivo ali do projeto aqui no meu caso eu tenho o vídeo web color foi uma página que eu utilizei um vídeo aqui no caso web color que é a página com fundo colorido tem aqui uma ferramenta que eu utilizo para teleprompter se você baixar tem várias sistemas que eu utilizo aqui de exemplo mas eu coloco o nome aqui, tem o conversão temperatura, tem diversos repositórios aqui na minha conta. Então você vai ver ali o nome do seu projeto e vai colocar como nome do repositório.

**[03:18]** E ele segue um padrão, eu tenho que colocar aqui logo depois do namespace, uma barra e colocar aqui o repositório dessa forma aqui e no caso aqui a gente vai utilizar na o barra conversão temperatura o fabrício mas a gente acabou de ver que tem aqui o repositório na conversão temperatura e tal, o que você vai fazer? Você vai utilizar ele, vai atualizar? Eu posso atualizar aqui, mas eu já tenho ele aqui, eu vou fazer o seguinte, eu vou deletar esse cara, eu vou vir aqui, delete repositório e vou deletar aqui para gente subir de novo certo então você vê que é fácil dele tá já dele tem aqui e a gente vai utilizar ele daqui a pouquinho então o formato que eu vou utilizar é nem espécie repositório e por último na mais não menos importante eu vou especificar a tag. A tag vai ser o versionador da imagem porque como você viu dentro do repositório eu posso ter várias versões diferentes de imagem e aqui o que você vai colocar na tag? Você pode colocar o número da versão, você pode colocar ali como eu botei o fundo da cor de fundo da página enfim ele vai aceitar aqui qualquer coisa. Mas eu recomendo que você coloque ali o número da versão, algo nesse sentido. Se você estiver trabalhando com um ambiente de homologação, coloque um homologue na frente.

**[04:58]** Produção, você vai colocar ali só o número realmente. Mas cara, segue um padrão. Ele vai aceitar aqui qualquer formato, mas eu recomendo que você utilize ele em um padrão que seja comum de mercado. Normalmente, o número mesmo da versão ali da aplicação vai funcionar tranquilo. Então, aqui no caso, eu vou botar aqui no nosso exemplo aqui um V1 aqui para representar a versão 1 da conversão temperatura. Então, eu vou sempre pouquinho diferente o namespace, vai ter alguma diferença, mas basicamente é isso aqui.

**[05:51]** Quando a gente for trabalhar com repositório privado, eu vou mostrar com mais detalhes, certo? Mas basicamente você vai trabalhar assim. Você deve estar se perguntando, né? Pô, Fabrício, legal, você mostrou aqui esse padrão de namespace, você colocou aqui um exemplo, mas, pô, quando a gente trabalhou lá com a nossa aplicação, se olhar aqui no Dockerfile, eu tenho simplesmente Ubuntu. Não tem ali um namespace, só tem um repositório. O que acontece? Se eu pegar aqui o nome Ubuntu e procurar aqui no Docker Hub, colocar aqui o nome Ubuntu, você vai ver que a imagem existe aqui, mas ela tem um detalhe aqui diferente. Ela aparece como uma imagem oficial, Docker Official Image. Então, o que acontece? Imagens que não tem namespace, eu já entendo que são imagens oficiais. Então, quando a gente vê aqui o Ubuntu, eu sei que, putz, é uma imagem oficial, pertence à própria Docker. Mas, se a gente entrar aqui no repositório e olhar aqui, eu tenho as tags, eu tenho a versão, né, de cada, da minha imagem aqui, ó, eu tenho a versão Jami, eu tenho a focal, tenho aqui, ó, 23.10, 23.04 e por aí vai, eu tenho as imagens aqui versionadas, as imagens aqui do Ubuntu. Então, é importante seguir essa padronização aqui de nome, senão não vai funcionar, beleza? Então o próximo passo vai ser a gente agora pegar a nossa imagem

**[07:35]** e colocar na nomenclatura correta seguindo esse padrão.

---

← [Docker Hub](../m11-docker-registry/dp05-m11-a02-docker-hub.md) · [Renomear imagens com Docker Tag](../m11-docker-registry/dp05-m11-a04-renomear-imagens-com-docker-tag.md) →
