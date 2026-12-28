---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "CI com Docker"
aula: 1
titulo: "Criando Dockerfile"
duracao: "05:22"
status: transcrita
conteudo_id: 6785
video_id: "da91b38e-d5ca-4c06-80a6-e1e976304b3a"
temas: []
---

# Criando Dockerfile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [CI com Docker](f304-m04-ci-com-docker.md)

← [Trabalhando com Strategy Matrix](../m03-iniciando-com-ci/f304-m03-a05-trabalhando-com-strategy-matrix.md) · [Errata - Criando Dockerfile](../m04-ci-com-docker/f304-m04-a02-errata-criando-dockerfile.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar uma nova fase aqui nesse nosso processo de integração contínua, porque nós vamos começar a falar de imagens, containers, subir essas imagens no Docker Hub da vida, para que nós possamos utilizar essa imagem como base para o nosso deploy. Então está aí um dos assuntos que você não pode perder e ignorar de forma alguma. Nos dias de hoje trabalhar com containers é mais do que, virou quase que uma obrigação, e é por conta disso que a gente vai entender todos esses pontos. Bom, vamos lá. Parando onde a gente continuou, nós temos o pentelhinho aqui. Bom, o que está acontecendo aqui, somente para a gente fechar, é que a gente tinha um status check chamado check application e ele não existe mais, concorda? Porque a gente mudou para o status check chamado check application 1.14, 1.15, que ele roda no nosso pull request. E como esse cara não existe mais, basicamente esse cara não vai rodar. Então, por conta disso, nós temos que desabilitar ele lá no nosso branch, para que ele não fique nos pentelhando aqui.

**[01:12]** Então vamos lá rapidamente, eu vou chegar aqui em settings, vou aqui em branch, na parte de branch eu vou aqui editar as regras do develop e você vai ver aqui, que o check application está ticado, mas eu vou colocar como required esses dois aqui no final das contas, que foram os novos que a gente colocou. Eu não lembro se a gente fez isso para o main, mas eu não estou preocupado no momento, deixa eu dar uma olhada se o main a gente fez alguma mudança, alguma coisa, mesma coisa aqui então para o main. Maravilha pessoal, então a gente está pronto aí para começar em relação a trabalhar com imagens. Então para a gente trabalhar com imagens, primeiramente eu vou criar um docker file aqui na nossa aplicação. Então vamos lá, vamos aqui, está aqui a nossa aplicação.

**[02:05]** Então vou chegar agora aqui e vou criar o nosso querido docker file. Esse nosso docker file, ele vai nos ajudar a gerar essa nossa imagem e eu quero que essa imagem seja utilizada como base para eu trabalhar lá no GitHub Então para cá, então vou colocar aqui from golang 2.latest Vou colocar latest aqui mesmo, somente para exemplificar, pessoal, de forma geral você nunca utiliza latest para gerar suas imagens, porque essa latest sempre está mudando, então normalmente você coloca uma versão fechada ou alguma coisa desse tipo. Agora aqui eu vou setar um workd, eu vou colocar, sei lá, barra app, por exemplo, e agora eu sei que eu tenho que gerar o build dessa minha aplicação. Então eu vou dar aqui um run, go build, eu vou dar um "-o", para escolher o nome do arquivo, eu vou chamar math, para ele gerar o nosso executável e depois disso eu vou rodar um comando, sendo que esse comando aqui, ele vai rodar o nosso math executável aqui, legal? Então essa que a nossa ideia, da nossa nosso docker file. Vamos ver se essa parada funciona, pessoal como que eu vejo se isso aqui funciona? Deixa eu tirar daqui, eu vou gerar uma imagem básica aqui, então vou dar um docker build "-t", só para ele gerar essa imagem aqui, docker build "-t", e ele não achou nenhum go file

**[03:48]** dentro da pasta, a go build "-a", claro, está faltando uma coisinha aqui, eu tenho que dar um copy, ponto para ponto, origem e destino, então o que eu estou fazendo, eu estou copiando todos esses arquivos aqui para dentro da minha imagem, para daí rodar o go build, se não, não ia funcionar mesmo, vamos lá, só fiz isso para ver se você estava esperto, tá? Então vamos rodar o docker build, aparentemente funcionou, agora eu vou dar um go, um go não, um docker run "-rm", teste aqui pra gente, vamos ver se ele vai imprimir 20, que é o resultado da nossa aplicação aqui pra gente, imprimiu 20, então significa que essa nossa imagem está bonitona, é isso mesmo, a nossa imagem está bonitona, então a partir de agora, o que nós temos aqui é o docker file do nosso programa, legal? Então por conta disso, nós vamos depois comitar esse nosso docker file, e também depois que nós comitarmos esse cara, nós também vamos fazer com que a gente consiga dar o build dessa imagem, e na hora que a gente der o build dessa imagem, a gente pode subir essa imagem, por exemplo, no docker run, legal? Então no nosso próximo vídeo, a gente vai iniciar e fazer todo esse processo, bora!

---

← [Trabalhando com Strategy Matrix](../m03-iniciando-com-ci/f304-m03-a05-trabalhando-com-strategy-matrix.md) · [Errata - Criando Dockerfile](../m04-ci-com-docker/f304-m04-a02-errata-criando-dockerfile.md) →
