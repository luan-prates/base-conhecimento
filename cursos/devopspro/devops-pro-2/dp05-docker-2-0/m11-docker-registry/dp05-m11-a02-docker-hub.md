---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Registry"
aula: 2
titulo: "Docker Hub"
duracao: "05:38"
status: transcrita
conteudo_id: 502
video_id: "50d730e9-3167-4412-9d26-9e603065005f"
temas: []
---

# Docker Hub

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Registry](dp05-m11-docker-registry.md)

← [Introdução ao Docker Registry](../m11-docker-registry/dp05-m11-a01-introducao-ao-docker-registry.md) · [Sua imagem com o nome certo](../m11-docker-registry/dp05-m11-a03-sua-imagem-com-o-nome-certo.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos conhecer então o Docker Hub. Para acessar o Docker Hub é muito tranquilo, é só colocar aqui hub.docker.com e você vai entrar aqui na página principal do Docker. É importante você criar aqui a sua conta. Você pode criar a conta com o Java vinculado aqui ao Google, utilizando o GitHub, colocando aqui o seu e-mail, fazendo todo o processo aqui de criação da conta. A conta é gratuita, você não paga nada, você não tem que colocar cartão de crédito, você não tem que fazer nada disso. É simplesmente preencher aqui, colocar seu e-mail, colocar o usuário, colocar a senha e finalizar o cadastro. Assim que você finalizar o cadastro, você vai entrar numa tela parecida com essa aqui.

**[00:48]** No seu caso, se você tiver feito o cadastro agora, isso aqui vai estar vazio. Por que isso? Porque cada um desse, cada registro aqui, é um projeto meu, é um repositório de imagens que eu tenho. Então, toda vez que você faz o cadastro, você vai ter o seu usuário, aqui, no caso, o meu, Fabrício Veronese, o seu usuário vai ser o que você cadastrou, e esse usuário vai ter diversos repositórios, onde você vai colocar a imagem de um projeto específico, e dentro de cada projeto, ou melhor, de cada repositório, você vai ter as versões daquela imagem, que aqui nós chamamos de tags. No caso aqui, tem essa imagem N-Prompter, que no caso tem aqui a versão 1.

**[01:35]** Mas deixa eu entrar aqui num outro repositório. Aqui, eu tenho o WebColor, que eu utilizo aqui bastante. Aqui, eu tenho dentro do meu repositório webcolor onde eu tenho essa imagem webcolor eu tenho duas versões onde eu taguei aqui a versão green e a versão blue que é uma aplicação web que tem um fundo azul verde você já deve ter visto aí é em algum conteúdo meu senão você vai ver aqui depois aqui no decorrer do curso mas é esse cara tem duas versões certo então cada um desses aqui vão ser os repositórios é importante o seguinte quando você cria uma conta na no doc hub além do seu usuário do seu namespace que a gente chama aqui é padrão que vai ser o seu namespace que a gente chama aqui é padrão que vai ser o seu usuário você pode criar também é organizações eu no caso aqui ó tem um cubi deve aí ou tem jornada com o bernet você pode criar também específico para organização e vincular a sua conta então cada um desses aqui o seu usuário de cadastro e também organização vai ser um namespace.

**[02:46]** E aí cada cadastro aqui, cada namespace vai ter aqui os seus repositórios. Então você tem o namespace, que vai ser o nome da sua conta ou da sua organização. Você tem os repositórios e você tem também as tags da imagem que são as versões daquela imagem novamente o cadastro aqui para você trabalhar no dockerrub ele é gratuito você não vai pagar nada mas para você colocar aqui as suas imagens para você armazenar as suas imagens gratuitamente é você vai ter que colocar essas imagens como públicas. Ou seja, qualquer um vai ter acesso aos seus repositórios, às imagens dos seus repositórios.

**[03:32]** É claro que não vai poder fazer alteração, subir imagem nova, mas vai poder ali baixar a imagem e utilizar a qualquer momento. Então, não coloque aqui nenhum projeto seu pessoal algo comercial da sua empresa não faça isso utilize um repositório privado para esse cenário a gente vai ver como fazer isso aqui também ou você pode pagar aqui para o dockerhub fazer aqui um upgrade e pagar aqui para utilizar de forma privada e aí tem aqui diversas formas de contratação tem um pró tem o tins tem um business e aqui o pró ele já dá aqui é repositórios privados aqui de forma ilimitada certo além da quantidade de pull request aqui de ou melhor de pull de imagens que você pode fazer ali por dia Ou seja, baixar a quantidade de imagens aqui que você vai fazer com a sua conta Mas, assim, em relação a essa limitação de pool, né?

**[04:34]** De baixar as imagens do repositório aqui do DocHub Cara, eu nunca tive problema com isso Então, relaxa, isso não vai ser um problema pra você, beleza? Se eu não me engano, deixa eu dar uma olhada aqui mas se eu não me engano você com a conta gratuita você pode ó deixa eu vir aqui em criar repositório aqui ó você pode criar um repositório privado tá então você pode selecionar aqui ó público privado e vai vai vai conseguir fazer pelo menos um aqui de boa. Mas calma, a gente vai trabalhar aqui mais com repositório privado, e a gente vai voltar aqui. O importante é você agora fazer o cadastro aí no Docker Hub, chegar aqui onde eu estou, lógico que o teu vai estar aqui vazio, para a gente dar o próximo passo agora, que é entender o padrão de nomenclatura aqui da imagem, que a gente vai ter que colocar agora, para poder subir a nossa imagem aí para o repositório.

**[05:35]** Então, faz aí o seu cadastro e vamos para o próximo passo.

---

← [Introdução ao Docker Registry](../m11-docker-registry/dp05-m11-a01-introducao-ao-docker-registry.md) · [Sua imagem com o nome certo](../m11-docker-registry/dp05-m11-a03-sua-imagem-com-o-nome-certo.md) →
