---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Trabalhando com imagens"
aula: 2
titulo: "Criando primeira imagem com Dockerfile"
duracao: "07:10"
status: transcrita
conteudo_id: 6706
video_id: "ab693a29-b094-4c29-be4a-1d23b99cf1f1"
temas: []
---

# Criando primeira imagem com Dockerfile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Trabalhando com imagens](f302-m04-trabalhando-com-imagens.md)

← [Entendendo imagens e DockerHub](../m04-trabalhando-com-imagens/f302-m04-a01-entendendo-imagens-e-dockerhub.md) · [Avançando com Dockerfile](../m04-trabalhando-com-imagens/f302-m04-a03-avancando-com-dockerfile.md) →

## Transcrição

**[00:00]** Agora que você entendeu a ideia básica sobre imagens, a gente rodou um comando e tudo mais, eu vou chegar nesse momento agora aqui e a gente vai começar a manipular um pouquinho melhor essas imagens. E por que eu estou dizendo isso? Porque nós vamos começar a trabalhar com uma receita de bolo pra gente criar as nossas próprias imagens. É isso mesmo. E é por conta disso que eu estou com o meu Visual Studio Code aberto aqui, porque nós vamos criar nossas imagens docker e nesse nosso caso eu vou criar um camarada chamado de docker file, legal? O que é o docker file, pessoal? O docker file é a receita de bolo, tá?

**[00:47]** Vamos imaginar que a gente vai fazer um bolo e a gente tem passo a passo do que a gente precisa fazer aqui para o nosso bolo, legal? E é por conta disso que nós temos o nosso docker file. O docker file é um dos arquivos principais para a gente conseguir chegar onde a gente está querendo. Então o que acontece, pessoal? Vamos imaginar que nós estamos criando aí uma imagem, tá? A gente está querendo trabalhar aqui com o docker e eu estou gostando daquela minha imagem do nginx, legal? Mas o que acontece é que às vezes eu preciso entrar lá no meu nginx e para fazer alteração em algum arquivo eu preciso instalar o Vim.

**[01:33]** Lembra que isso aconteceu? A gente teve que dar um apt-get update e a gente teve que dar um apt-get install Vim para a gente poder editar um arquivo. Eu queria poder ter uma imagem exatamente igual àquela, mas já com o Vim instalado. Como que eu consigo fazer? A gente consegue fazer isso utilizando o famoso docker file. Então basicamente a ideia aqui em relação ao docker file é você sempre partir de uma imagem. Até o meu próprio Visual Studio Code ele está sugerindo aqui, from base image. E se eu der um enter aqui eu vou colocar o nome da minha imagem base que eu estou querendo trabalhar. Nesse caso eu vou colocar aqui nginx, legal? E depois do nginx eu posso colocar inclusive a tag que eu vou trabalhar. Então eu vou colocar aqui latest, legal?

**[02:26]** Então sempre quando eu for criar uma imagem minha eu vou criar essa imagem a partir de uma imagem existente, legal? E agora com isso eu vou poder começar a rodar comandos aqui pra mim, legal? Então como que eu rodo um comando? Eu posso colocar run, tá? E nesse caso eu posso dar assim, run apt-get update. E quando eu quiser executar e gerar uma imagem pra mim a partir desse docker file, ele vai pegar uma imagem padrão do nginx e daí vai rodar um apt-get update. Depois disso eu quero que ele dê um run apt-get install Vim. Eu vou colocar "-y", pra ele confirmar automaticamente a instalação. Senão ele vai perguntar se eu quero instalar e vai ficar travado ali, legal? Então é isso que eu quero fazer aqui nesse, por enquanto, aqui, nisso que eu estou trabalhando, legal?

**[03:31]** Agora vamos abrir aqui o meu terminal, tá? Vamos abrir aqui o meu terminal e eu quero agora fazer a brincadeira funcionar. Eu quero gerar a minha primeira imagem docker. Como que eu gero a minha primeira imagem docker? Eu vou rodar aqui o docker build, tá? "-t", que é o nome da minha imagem, ou seja, a tag que eu vou dar, o nome da minha tag que eu vou dar é Wesley Williams, que é o meu usuário lá no docker hub, e eu recomendo que você crie o seu também. E o nome da minha imagem que eu vou chamar ela de indinex, com o Vim. Dois pontos latest, ok? E aqui eu vou dar ponto. Por que que é ponto? Esse ponto ele pergunta em qual pasta do seu computador existe o docker file. E eu vou falar ponto na pasta atual, na pasta que eu estou, legal? Então agora eu vou dar um enter e ele vai fazer o que eu acabei de pedir, legal? Então ele está gerando aqui pra mim, perceba que ele está rodando os comandos, e prontinho, olha só, gerou a minha imagem. Vamos olhar aqui o que ele acabou de fazer? Seguinte, se você perceber aqui, olha só que interessante.

**[04:59]** Vamos lá, cadê bonitão, cadê bonitão? Aqui ó, primeiramente ele fala assim, olha, eu tenho três passos aqui pra seguir, tá? Por que? Porque eu tenho o passo 1, que é a imagem, o passo 2 e o passo 3. Basicamente é isso que ele está falando aqui, ó. Passo 1 do I3, usar a imagem indinex, latest. Opa, tá aqui, eu já tenho essa imagem. Passo 2, rodar o apt-get update, ele roda o comando apt-get update. Passo 3, rodar apt-get install win-y. Achou, rodou o comando inteiro aqui, rodou, rodou, rodou, até que ele falou, a imagem foi concluída com sucesso, esse é o ID da imagem e ela foi tagueada com esse nome. Então a partir de agora, se eu rodar um docker images aqui pra mim, você vai ver agora aqui que eu tenho uma imagem chamada de Wesley Williams barra indinex com win, legal? E agora, olha só que maneiro, eu posso chegar aqui e dar um docker run menos it, o indinex com win, vou dar um bash e olha só galera, eu estou entrando na imagem que eu mesmo criei, e se eu colocar win, oi, ele vai abrir o win aqui pra mim, legal? Ou seja, eu tô com a imagem idêntica a do indinex, porém, nesse momento agora, eu tô com o win instalado, então essa que é a principal diferença entre a imagem que a gente estava trabalhando, legal? Então isso aqui é o

**[06:42]** nosso primeiro ponto, é a criação da nossa primeira imagem utilizando o docker file. Obviamente galera, que o docker file, ele vai muito além de apenas poder rodar run, e é isso que a gente vai ver no nosso próximo vídeo.

---

← [Entendendo imagens e DockerHub](../m04-trabalhando-com-imagens/f302-m04-a01-entendendo-imagens-e-dockerhub.md) · [Avançando com Dockerfile](../m04-trabalhando-com-imagens/f302-m04-a03-avancando-com-dockerfile.md) →
