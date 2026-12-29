---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Registry"
aula: 5
titulo: "Enviando a sua primeira imagem para o Docker Hub"
duracao: "10:04"
status: transcrita
conteudo_id: 505
video_id: "43287ab6-c7eb-4eb5-980b-e40926b5e4c2"
temas: []
---

# Enviando a sua primeira imagem para o Docker Hub

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Registry](dp05-m11-docker-registry.md)

← [Renomear imagens com Docker Tag](../m11-docker-registry/dp05-m11-a04-renomear-imagens-com-docker-tag.md) · [Quiz 05](../m12-quiz-05/dp05-m12-a01-quiz-05.md) →

## Transcrição

**[00:00]** Vamos lá, a forma que eu tenho para subir a imagem lá para o meu Docker Hub é utilizar o comando docker push. Esse comando é sempre utilizado para você pegar uma imagem e subir para o Docker Registry referente ali que você vai subir. No caso aqui, o Docker Hub. Mas você vai utilizar também quando for subir para o seu repositório privado, para o Azure Container Registry, para o Elastic Container Registry da AWS, e por aí vai. Sempre vai utilizar o Docker Push. A gente vai ver depois nesses Cloud Providers, no ambiente privado também. Mas vai ser basicamente sempre com o Docker Push. Certo? Então, putz, é só pegar aqui docker push, colocar Fabrício Veronese, barra, conversão, temperatura, aqui, V1 e mandar subir?

**[00:56]** Será? Vamos ver se funciona. Docker push, Fabrício Veronese, coloco o nome aqui da minha imagem, executo, vamos ver o que vai acontecer. Por isso, Veranês coloca o nome aqui da minha imagem, executa, vamos ver o que vai acontecer. Olha só, ele fala, olha, request access to resources denied. O que aconteceu? Cara, beleza, eu coloquei aqui o padrão de nomenclatura correto, especifiquei meu namespace, qual é o owner dessa imagem, que é o proprietário dessa imagem, sou eu. O repositório que eu vou subir lá, conversão temperatura, botei a tag. Mas, cara, em momento nenhum aqui, eu autentiquei lá no Docker Hub. Putz, como é que a minha ferramenta de série I sabe que eu sou eu para subir lá no Docker Hub?

**[01:42]** Putz, eu executei aqui. Pô, meu amigo, quer você, né? Para subir, assim, para um repositório que não pertence a você, ou melhor, nem sei se pertence a você. Então, antes eu tenho que autenticar aqui com o meu docker para poder subir a imagem. E aí, eu vou utilizar aqui o docker login, né? Eu vou fazer aqui o processo de autenticação. E aí, ele vai pedir aqui o meu usuário. Eu vou colocar Fabrício Veronese. Vou colocar aqui a minha senha. Será que eu lembro da minha senha? Vamos ver aqui se é essa senha aqui. Dá errada. Vamos botar aqui a senha correta. Beleza, deixa eu botar aqui a senha correta. Beleza, deixa eu botar aqui. Beleza, vamos ver aqui se foi.

**[02:31]** Agora foi. Então, autentiquei lá no Docker Hub. E agora o Docker Post vai funcionar. Se eu executar aqui o Docker Post dessa vez, olha só ele vai lá e funciona e percebe olha que coisa interessante ele vai subindo a imagem para o repositório em camadas também toda aquela camada de file system que eu crio ali que eu vou empilhando para criar a minha imagem isso não é só utilizado no processo de construção da imagem mas também no processo de envio porque olha só que interessante ele me mostra inclusive aqui ó que parte das camadas de construção dessa imagem ele já tem lá no doc hub que é referente ao Ubuntu eu já estou utilizando a imagem do Ubuntu como base ele não sobe essa parte aqui ele só sobe as camadas que eu adicionei então eu ganho também otimização não só na construção mas também no envio da imagem e também na hora de baixar aqui para o meu ambiente. Mas então, agora eu tenho a minha imagem lá no Docker Hub.

**[03:47]** Se eu entrar agora lá no meu Docker Hub, ver aqui no principal, eu tenho o conversão temperatura. Inclusive, no vídeo anterior, a gente excluiu aqui, eu excluí esse repositório na porque já tinha aqui e você percebe que eu não tinha que fazer nada eu não adicionei não vem aqui no cadastro nada disso o simples fato de eu ter autenticado a aqui no meu na minha máquina aqui com o doc e ter executado o push ele já criou o repositório pra mim, sobe a imagem, coloca a tag e tá tudo certo. Então aqui, ó, eu tenho a minha imagem aqui e a v1, certo?

**[04:36]** Então agora, o que eu vou fazer? Eu vou subir a tag latest. Então pra isso eu venho e coloco, ó, docker push, vou botcker push, vou copiar aqui o nome, Fabrício Veronese com versão temperatura, e aí eu coloco aqui o latest, ou eu posso não colocar nada, quando eu não coloco aqui a tag, ele já entende que é o latest, se eu executar lá, ele já pega a tag default, e que maneiro olha que interessante ele não subiu na verdade nada ele já falou olha essas layers aqui já existem lá no docker hub eu acabei de subir na a imagem com a tag v1 então ele não fez nada ele só simplesmente adicionou lá no repositório a tag latest e está tudo certo.

**[05:26]** Se eu vir aqui, atualizar, ele vai e aqui, tem agora as duas imagens, certo? E aí eu consigo ver que as duas imagens estão aqui. Então, vamos fazer um teste? Vamos verificar se eu consigo baixar aqui? Para isso, eu vou limpar aqui o meu ambiente, certo? Vou executar aqui o doc image rm. E aí, vou fazer aqui um macetinho maroto. Anota aí. Vou botar aqui, dólar, abre parênteses. Doc image rs, menos q. Para deletar aqui a imagem. Aí, bota que eu tenho múltiplos repositórios utilizando esse cara. O que eu vou ter que fazer aqui?

**[06:11]** Eu vou forçar a exclusão, beleza? Eu vou botar aqui, ó, menos F para forçar. Beleza, ó, ele excluiu, né, geral. E agora, o que eu vou fazer? Eu vou também executar um docker system prune Para limpar aqui tudo em relação ao meu ambiente Ele vai limpar aqui a parada toda Você vê que ele limpou aqui, 382 MB de espaço Então, executa aí o docker image.rm Depois o docker system prune para ele limpar tudo e aí eu posso fazer aqui o download da minha imagem de duas formas eu posso executar o container executando lá com docker container run que ele já vai baixar automaticamente se a imagem não tiver aqui local ou eu posso executar aqui ó o docker pool o docker pool ele é utilizado para simplesmente baixar a imagem ele baixa e não faz mais nada armazena aqui local e não faz mais nada então eu vou executar aqui docker pool Fabrício Veronese barra conversão temperatura vou botar aqui o v1 coloca aqui e ele vai baixar aqui a imagem vai fazer todo o processo aqui ó de download das camadas da minha imagem e vai armazenar aqui localmente você vê que agora ele tá fazendo realmente o pool das camadas. Ainda não tinha localmente aqui. Se eu executar agora o docker image rs, tá lá, ó. Eu tenho aqui

**[07:51]** o... a minha imagem aqui armazenada. Beleza? Ou, eu posso vir aqui também, docker container run, botar aqui o "-d", "-p", 8080, vou botar aqui Fabrício Veronese, barra, conversão, temperatura, e aí agora eu vou fazer o seguinte, eu não vou botar o v1, eu vou botar o latest, porque eu, a princípio, não tenho ele aqui ainda, ele vai lá verificar no Docker Hub. Então, executo. Vamos ver o que vai acontecer. Olha lá. Ele falou, ele não achou aqui localmente. Vai fazer o pooling da imagem, vai baixar localmente.

**[08:39]** Só que, como a imagem latest é igual à imagem v1, o processo é muito rápido, porque ele vê que já tem aqui, só está com a tag v1, ele adiciona e executa aqui o container. Se eu executar então aqui agora, docker container ls, está rodando aqui a minha aplicação. Se eu executar aqui o docker image ls, eu tenho aqui as duas imagens, são iguais, mesmo tamanho, mesmo id, e se eu vir aqui e for em localhost 8080, tá lá, ó, a minha aplicação tá rodando aqui com um container. Só que agora eu peguei a imagem remotamente, certo?

**[09:26]** só que agora eu peguei a imagem remotamente certo então é isso que eu quero que você saiba por enquanto em relação ao docker hash como pegar a imagem subir lá pro seu docker hub fazer a distribuição daqui a pouco a gente vai evoluir um pouco mais na parte de containers ea gente vai voltar a fazer algumas coisas diferentes lá no resto. Mas, por enquanto, o que você precisa, cara, está de bom tamanho. Mas a gente vai dar mais uns passos. Vamos voltar agora para a imagem e entender como a gente pode otimizar aqui a construção dessa imagem e melhorar aqui o Dockerfile que a gente criou.

---

← [Renomear imagens com Docker Tag](../m11-docker-registry/dp05-m11-a04-renomear-imagens-com-docker-tag.md) · [Quiz 05](../m12-quiz-05/dp05-m12-a01-quiz-05.md) →
