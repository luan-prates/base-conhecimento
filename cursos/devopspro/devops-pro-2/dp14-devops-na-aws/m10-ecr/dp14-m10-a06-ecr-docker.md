---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "ECR"
aula: 6
titulo: "ECR Docker"
duracao: "11:03"
status: transcrita
conteudo_id: 999
video_id: "991284ae-7be6-4b0d-bb67-d274ae486ad6"
temas: []
---

# ECR Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [ECR](dp14-m10-ecr.md)

← [ECR prática Web](../m10-ecr/dp14-m10-a05-ecr-pratica-web.md) · [ECR Heml](../m10-ecr/dp14-m10-a07-ecr-heml.md) →

## Transcrição

**[00:00]** Show de bola! Então agora você tem aí criado o seu registro na AWS com o SR, só que a gente tem aqui, deixa eu até voltar aqui para a minha tela, eu tenho aqui os dois repositórios vazios. E o objetivo de um registro, de um repositório de imagens, é ter ali as imagens de containers das minhas aplicações, no caso aqui eu vou ter de uma aplicação como é que eu faço para poder subir a minha imagem você vai ver que é bem simples, passo a passo bem simples, você consegue resolver aqui eu não vou focar na construção da imagem em si a gente vai utilizar uma imagem que já existe e vamos simplesmente renomear ela então aqui no caso eu tenho o meu doc rodando não vou executar aqui o doc image ls opa deixa eu subir aqui o meu serviço docker deixa ele terminar aqui de subir, beleza eu já iniciei aqui o docker, se eu executar aqui o docker, ele já está rodando eu vou fazer o seguinte eu vou executar o docker image ls no caso eu não tenho nenhuma imagem criada aqui eu vou fazer o seguinte, como eu disse eu não vou entrar aqui em detalhes sobre construção de imagem em Docker.

**[01:29]** Para fazer a construção de imagens, recomendo que você assista o curso de Docker, onde eu mostro como criar, boas práticas e tudo mais. Eu vou fazer o seguinte, eu vou utilizar aqui uma imagem já existente. Vou utilizar a imagem do Nginx. Então, eu vou executar o Docker Pool para eu baixar essa imagem do Nginx. Vou utilizar a latest mesmo. E aí, vou rodar aqui. Ele vai baixar aqui a imagem para mim. Certo? Aí, eu vou ter a imagem local aqui na minha máquina. Beleza. Aqui, foi. Beleza, aqui, foi, beleza. E se eu executar aqui agora docker image ls, eu vou ter aqui a minha imagem.

**[02:15]** Agora eu quero pegar essa imagem e subir para o meu SR, para o meu repositório de imagens na AWS. Primeira coisa que eu vou ter que fazer é autenticar no meu SR, autenticar o meu usuário, dizer aqui pro meu docker que eu tenho permissões, que eu sou eu lá pra poder subir a minha imagem. E onde é que estão esses comandos? Como é que eu faço pra executar esses comandos como é que eu faço para executar esses comandos na na própria terminal web aqui do SR eu tenho aqui ó o comando ou melhor os comandos para executar aqui ó a autenticação e o envio então se eu pegar aqui ó esse comando aqui e copiar e colar aqui óvio, eu tenho que ter aqui o AWS CLI na minha máquina, se você for executar numa pipeline ou qualquer ambiente, você tem que ter o AWS CLI instalado e autenticado com o AWS Configure no seu usuário e aí eu vou executar esse comando, executo ele vai autenticar ali pra mim, vamos lá, beleza autenticou, então. Vamos lá. Beleza. Autenticou.

**[03:25]** Então agora o Docker já sabe quem sou eu. Para poder subir a imagem. E se eu vir aqui na listagem da imagem. Eu estou utilizando a imagem do Nginx. Mas para o Docker entender para onde ele vai enviar. Eu preciso renomear essa imagem. Utilizando o padrão correto com o meu endereço, o namespace o nome do repositório e a tag para enviar corretamente e aí eu vou utilizar aqui o docker tag para poder fazer aqui alteração nesse nome então eu vou utilizar aqui a imagem do Nginx docker tag Nginx, que eu vou utilizar aqui a imagem do Nginx docker tag Nginx, que eu vou utilizar essa imagem, e eu vou utilizar aqui o nome que já tem aqui, inclusive ele tem um docker tag também, mas eu vou copiar só aqui essa URL antes da tag porque aí aqui eu vou colocar uma tag onde eu vou botar aqui o v1.

**[04:28]** Executo, beleza, se eu vir aqui, docker-gls, eu tenho aqui as duas tags agora. E aí para subir, docker push, como a gente faz em qualquer imagem, só que com o padrão correto. imagem só que com o padrão correto docker push coloca aqui v1 executo e ele vai subir a imagem para mim lembrando que ele vai subir com as camadas igualzinho como se fosse ali no docker hub só que eu tô subindo para o registro da aws utilizando o s, ele vai enviar aqui para mim, beleza vamos deixar ele terminar aqui vamos lá, ok e aí, se a gente vir aqui agora, no nosso registro está lá, a imagem criada, se eu entrar aqui na imagem, ele mostra aqui para mim os detalhes inclusive, ele faz o scan aqui de vulnerabilidade quando sobe, inclusive tem aqui vulnerabilidade, eu posso escanear novamente ele vai mostrando aqui todas as informações e como é que eu posso se eu clicar aqui, ele mostra mais detalhes sobre a vulnerabilidade então você vê que eu tenho o meu repositório e, por padrão, eu já consigo saber as vulnerabilidades da minha imagem.

**[05:52]** Ah, quero subir aqui uma outra imagem. Vou botar aqui, sei lá, um Docker. Vou executar aqui o Docker Pool e baixar o Fabrício Veronese barra conversão temperatura. Vou botar aqui o V1. Vou baixar aqui a imagem e eu vou subir esse cara como uma versão 2 aqui do meu repositório. Estou fazendo uma bagunça, subindo aqui o NGINX e o conversão temperatura, mas não tem problema, a ideia aqui é que você tem aqui a noção de como fazer essa essa criação e esse envio, beleza deixa eu extrair aqui, aqui ele baixou a imagem se eu vir aqui agora docker image ls, tá aqui, ó, docker, é, cadê?

**[06:49]** Aqui, ó, Fabrício Veronese conversão temperatura, e aí, beleza. Agora, eu posso fazer todo o passo a passo de novo, ó, vem aqui, no caso eu não vou autenticar, mas eu vou executar o docker tag, docker tag, colocando aqui a imagem, opa, pegar aqui a imagem correta, né, Fabrício Veronese, barra conversão, opa, conversão, traço, temperatura, botando aqui o v1, coloco aqui a tag, no caso vai ser o nosso v2 e aí eu executo o docker push colocando aqui a tag, e aí ele vai subir aqui lá para o repositório aí vai subir, olha lá beleza, está subindo ok deixei terminar aqui é o push, ok, vamos lá, ele está enviando, pushing, beleza, ok, agora, o que eu vou fazer aqui, eu vou verificar. Deixa eu atualizar aqui.

**[08:05]** Em algum momento, quando ele terminar aqui de enviar, está demorando um pouquinho, a internet está meio lenta. Aqui o processo de upload, mas não tem problema. Atualizando aqui. Vamos lá. Deixa ele terminar. Está aqui quase acabando. Beleza Atualizando aqui Vamos lá, vamos lá Vamos lá Cadê? Opa Aí já está finalizando V2, subiu aqui a imagem Você vê que tem o image size No caso tem uma diferença Aqui grande, né? Mas eu posso ver aqui V2, beleza Ele está fazendo aqui o scan Das vulnerabilidades Certo?

**[08:53]** Assim que eu subo ele faz aqui o scan Demora um pouquinho, leva um tempo Mas daqui a pouco ele aparece Cadê? Vamos ver Aqui Vamos lá, deixa ele terminar de carregar Aí ainda está aqui, ó Carregando Olha lá, agora apareceu Tem muito mais vulnerabilidade, né? Inclusive Mas tudo bem O objetivo aqui não é verificar as vulnerabilidades É subir aqui a imagem Então Dessa forma eu consigo utilizar Inc eu posso vir aqui ó doc image rm vou remover aqui todas as minhas imagens certo é que o doc mas de roupa e mais ls menos que poder estar aqui tudo a deixa eu ver aqui a botar aqui menos f para ele fazer o fóssil excluir aqui as imagens Ok eu posso agora executar um doc container-run menos de menos p80 "-d", "-p", 8080, 8080, e subir aqui, ó, utilizando o V2, vou subir o conversão temperatura, ele vai rodar aqui a minha aplicação em um container, só que pegando lá do meu registro da AWS.

**[10:21]** da AWS se eu abrir aqui no navegador vamos lá localhost 8080 deixa ele terminar aqui de baixar, ele está terminando aqui, deixa ele terminar, beleza aqui, ele fez aqui o download da imagem está executando, docker container ls a lá agora só atualizar a aplicação tá rodando então dessa forma você consegue pegar uma imagem e enviar para o seu repositório utilizando o sr agora vamos ver como subir um realmente

---

← [ECR prática Web](../m10-ecr/dp14-m10-a05-ecr-pratica-web.md) · [ECR Heml](../m10-ecr/dp14-m10-a07-ecr-heml.md) →
