---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 17
titulo: "Comparando Docker Commit com Dockerfile"
duracao: "07:58"
status: transcrita
conteudo_id: 500
video_id: "4dffabe4-2d26-4f14-bed6-39e81e29d148"
temas: []
---

# Comparando Docker Commit com Dockerfile

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [Imagem da aplicação com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a16-imagem-da-aplicacao-com-dockerfile.md) · [Quiz 04](../m10-quiz-04/dp05-m10-a01-quiz-04.md) →

## Transcrição

**[00:00]** Legal, então agora vamos fazer o seguinte. Eu tenho aqui a minha imagem, Docker Image LS. Eu tenho aqui a minha imagem com versão temperatura Docker Fire. Vamos comparar essa imagem com a imagem que eu crio com o commit. Então, no meu caso aqui, eu não tenho a imagem. Você pode ser que tenha aí. Como eu não tenho, eu vou fazer todo o processo de construção de novo, utilizando o Docker commit. É bom que você vai ver o trabalho que dá e, cara, definitivamente você vai utilizar o Docker file. Então, vamos lá. Vamos criar aqui novamente. Docker container run. Vou utilizar aqui o "-it", para entrar em modo iterativo. Vou entrar aqui com o "-p", utilizando a porta 8080. Nem precisaria colocar aqui, no caso é só para criar realmente a imagem, então não preciso colocar, vou utilizar a imagem Ubuntu, e eu vou entrar aqui, barra, bin, barra, bash, executo aqui, beleza, agora a gente vai fazer todo o passo a passo que a gente fez com o commit de instalar o node, fazer o copy e tudo mais como eu já tenho aqui na minha colinha aqui do Dockerfile todo o comando prontinho eu vou utilizar esse cara vou copiar aqui o node major que é a variável que eu preciso utilizar beleza e agora eu vou pegar aqui todo o comando e executar aqui a instalação do Node já vai facilitar muito aqui a minha vida deixa ele terminar e aí terminando eu vou fazer aqui o processo de copy legal então vou dar um clear aqui e agora eu vou fazer o container copy. Para isso, eu vou abrir aqui um terminal e vou entrar lá no diretório do conversão temperatura.

**[01:47]** CD, aula, conversão temperatura, SRC, com LS, está aqui todo o conteúdo. E agora, eu vou executar o docker container ls, pegar aqui o id e fazer a cópia. docker container cp, passar aqui o diretório corrente ele pegar aqui todos os arquivos necessários para criar aqui a imagem com a aplicação até o docker file vai junto mas não tem problema vamos botar aqui e vou copiar para dentro do meu container para o diretório barra app. Beleza? E fez aqui a cópia. Se eu vir aqui no meu container, ls, está aqui o app. Agora, eu vou fazer o seguinte.

**[02:34]** Eu vou entrar aqui no app. Dá um ls. E vou executar aqui o npm install. Para ele baixar aqui todas as dependências. Beleza? Baixou. Beleza, baixou. Beleza. E agora eu posso sair daqui e pegar esse container que eu criei aqui com todo o file system necessário para rodar aqui a minha aplicação e criar uma imagem com ele. Utilizando o Docker commit do Docker commit pegar aqui o id do container e eu vou criar aqui a imagem conversão temperatura-commit executo ele vai criar aqui a imagem demora um pouquinho beleza docker image rs agora eu tenho aqui as duas imagens você vê que o tamanho delas é bem parecido aqui docker commit e o docker file certo e vamos dar uma olhada, comparar esses dois utilizando aqui o Docker History.

**[03:47]** Vou pegar aqui o Docker History e vamos ver aqui o Docker Commit. Executo. Você vê, olha aqui, bem parecido com o que foi lá quando a gente utilizou o Docker Commit a primeira vez. Ele mostra as camadas do Ubuntu e mostra uma camada só a mais que é a camada onde eu utilizei o Bash e fiz todo o processo de instalação então aqui eu concentro tudo em uma camada de file system única com tudo que é necessário para rodar minha aplicação e aí se eu fizer aqui agora com o docker history com o temperatura com o docker file aqui ó já é diferente o processo você vê que ele tem muito mais camadas de construção ele tem aqui o do Ubuntu na e tem aqui todos todas as etapas de construção que eu fiz do docfire aqui ó quando eu adicionei aqui o argumento NodeJS o NodeMajor depois aqui ó o run do comando de instalação depois aqui ó o workdir que eu criei aqui a parte do copy, o run, tudo isso está aqui no meu processo de construção da minha imagem.

**[05:10]** Ah, Fabrício, mas putz, é legal aí, está tudo aqui numa única camada, não é melhor? Cara, não, não é melhor. Por quê? Porque acaba que eu não aproveito toda aquele aproveitamento de cache das camadas se eu quiser criar uma outra imagem com boa parte aqui dessas camadas de file system eu vou ter que executar todo o processo novamente então é legal você ter camadas finas de file system. E claro, é importante você ter isso aqui otimizado. Porque você pode ter várias camadas, que é bom ter várias camadas, você vai colocar aqui camadas infinitas.

**[05:55]** Mas o modo de construção é muito mais eficiente dessa forma por conta do aproveitamento de cache das camadas. Fora todo o processo né de automação versionamento cara do que utilizar do que é é o que você vai fazer no seu dia a dia você não vai fazer dessa forma com docker commit certo e aí para matar aqui para gente encerrar eu vou fazer aqui o seguinte, eu vou utilizar também aqui, ó, o inspect conversão temperatura, utilizando aqui o docker file. E aqui, ó, você já vê que está diferente em relação ao docker commit, porque eu não utilizei container, né, para criar aí a minha imagem, então ele não tem as informações do container e aqui ó você vê que ele tem muito mais layers de construção aqui no rootfs você tem aqui muito mais layers utilizadas para criar a imagem se eu ver aqui no commit e rodar aqui. Olha lá. Ele tem aqui as informações do container.

**[07:09]** E aqui ele só tem duas layers. Certo? Ah, Fabrício, mas, pô, é... Aqui, a imagem tá, putz, mesmo tamanho e tal, tá quase o mesmo tamanho e tal. O do comit tá até menor. Lembrando, né? Vou vou lembrar aqui vou reforçar para você que eu falei antes essas práticas aqui que eu fiz esse passo a passo que eu fiz de construção da imagem não foi o mais eficiente tem muito mais coisa aqui para gente otimizar então calma no próximo capítulo do curso eu vou falar sobre boas práticas de construção e você vai ver que isso aqui vai mudar e que isso aqui vai mudar

---

← [Imagem da aplicação com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a16-imagem-da-aplicacao-com-dockerfile.md) · [Quiz 04](../m10-quiz-04/dp05-m10-a01-quiz-04.md) →
