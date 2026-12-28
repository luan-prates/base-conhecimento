---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Desenvolvendo produtor e consumidor"
aula: 3
titulo: "Setando ambiente Go"
duracao: "04:13"
status: transcrita
conteudo_id: 7204
video_id: "068da66a-5b06-41fb-951d-7042715540f4"
temas: []
---

# Setando ambiente Go

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Desenvolvendo produtor e consumidor](f327-m03-desenvolvendo-produtor-e-consumidor.md)

← [Preparando ambiente para implementação](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a02-preparando-ambiente-para-implementacao.md) · [Criando e configurando producer](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a04-criando-e-configurando-producer.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já tem o nosso ambiente no ar, o que nós vamos fazer aqui? A gente vai acessar o nosso container da nossa aplicação Go, a gente vai iniciar a nossa aplicação Go, para que a gente comece a fazer as nossas brincadeiras aqui. Uma outra coisa importante que você deve estar reparando é que eu não estou utilizando o Visual Studio Code, estou utilizando a Golang, é uma ideia da JetBrains, que é muito boa para trabalhar com Go também, mas nada de obrigatório, você pode utilizar normalmente o seu Visual Studio Code para trabalhar com Go, instala lá a extensão, eu já estou bem acostumado a trabalhar com Go utilizando a Golang, por isso que eu estou preferindo utilizar ela, mas de forma geral você não vai ter grandes problemas aí. Maravilha?

**[00:47]** Então é o seguinte, vamos lá, eu vou dar um docker compose ps, vou acessar aqui o container que eu estou querendo entrar, então vou dar um docker exec-it o nome do container e vou dar um bash aqui para eu acessar esse camarada, legal? Se eu der um ls, você vai perceber que os arquivos que eu tenho aqui dentro do meu container são os mesmos arquivos daqui. E agora a gente vai começar a nossa brincadeira. Para que a gente consiga trabalhar com a parte de gestão de pacotes do Go, para que ele consiga gerenciar as nossas dependências, a gente vai utilizar o golmod, isso aqui é um comando que a gente inicia, que ele vai criar um arquivinho e ele vai guardar nesse arquivo todas as dependências externas da nossa aplicação. Então vou dar um golmod init e eu vou dar um github.com barra code edu barra fc2, full cycle 2 golcafca. Isso aqui é o nome do meu pacote que eu estou criando e eu estou colocando com esse nome, porque é nesse endereço que eu vou subir lá no github para vocês inclusive o fonte desse camarada. Você vai perceber aqui que ele criou um arquivo chamado gol.mod e aqui inclusive a minha ideia falou se eu quero já ter a integração com o golmod para a minha ideia já baixar automaticamente as dependências e ter o autocomplete e tudo mais e conseguir fazer as codas. Agora se você acessar aqui o meu golmod, você vai perceber que no final das contas ele criou apenas um arquivinho e nesse arquivinho ele fala qual é o meu módulo e qual é a versão do gol que eu estou utilizando.

**[02:29]** Porém conforme a gente for utilizar uma biblioteca externa e nesse caso a gente vai utilizar para biblioteca de casa, você vai ver que ele vai adicionar as dependências aqui pra gente. Fechadíssimo! Maravilha meu povo! Então agora apenas para garantir que tudo vai estar ok, eu vou fazer o seguinte, eu vou criar uma pasta chamada cmd que é onde a gente vai rodar os comandos da nossa aplicação, vou criar uma pasta também chamada de producer e eu vou criar aqui dentro um arquivo chamado de main.gol que é o arquivo principal que a gente vai rodar aqui a nossa aplicação. Então pra isso eu vou colocar o meu pacote main, fontmain aqui pra mim. Isso significa o que no final das contas, significa que eu estou no pacote main e eu tenho a função main e se você trabalha ou já ouviu falar no java ou qualquer coisa desse tipo, a gente tem o ponto de entrada nessa função. Então toda vez que a gente executar o nosso programa em gol, essa função vai ser a função que vai ser chamada aqui de início. Então vamos ver se é isso mesmo, eu vou dar um println e eu vou colocar aqui hello gol, legal? Agora eu vou executar essa parada aqui, eu vou guardar o gol, run cmd producer main.gol e ele tem que imprimir agora aqui pra mim hello gol aqui pra mim. Show de bola? Então nesse momento a gente tem a nossa aplicação em gol setada aqui. No nosso próximo vídeo a gente vai começar a fazer uma implementação do nosso producer utilizando o Kafka aqui pra gente. Fechadíssimo meu povo? Então até o nosso próximo vídeo.

---

← [Preparando ambiente para implementação](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a02-preparando-ambiente-para-implementacao.md) · [Criando e configurando producer](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a04-criando-e-configurando-producer.md) →
