---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "GitHub Actions e Containers"
aula: 2
titulo: "Container para Executar Jobs"
duracao: "10:02"
status: transcrita
conteudo_id: 952
video_id: "815f0b19-2724-4b79-9ccb-31bdd421d044"
temas: []
---

# Container para Executar Jobs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [GitHub Actions e Containers](dp07-m15-github-actions-e-containers.md)

← [Introdução](../m15-github-actions-e-containers/dp07-m15-a01-introducao.md) · [Container para Executar Jobs - Material](../m15-github-actions-e-containers/dp07-m15-a03-container-para-executar-jobs-material.md) →

## Transcrição

**[00:00]** Vamos começar aqui pelo uso de containers para executar os nossos jobs. Normalmente o que a gente vai fazer? Nós vamos declarar o runner, que pode ser o Windows, Linux e Mac. Mas o que acontece? Quando a gente fala em execução de jobs com o agente de execução do GitHub e utilizando o Linux, eu só tenho disponível o Ubuntu. E muitas vezes eu quero executar a minha automação em um outro ambiente Linux ou com requisitos diferentes do que tem realmente ali no meu agente de execução. Então, o que eu posso fazer aqui? Eu posso simplesmente criar uma imagem docker com tudo que é necessário para executar o meu agente e utilizar um container baseado nessa imagem para executar todo o meu job. como eu quero então vamos utilizar aqui o exemplo de um novo repositório aqui então deixa eu compartilhar que a minha tela aqui eu tô num projeto antigo e eu vou fazer aqui o seguinte eu vou criar um novo repositório certo e vou criar aqui é por containers certo pra gente começar aqui a trabalhar. Então, vai ser um repositório público, vou adicionar aqui o readme, tudo certo. Você pode utilizar aí o repositório que você tiver ou criar um novo aqui, como eu estou fazendo. E eu vou fazer o seguinte, eu vou criar aqui uma

**[01:40]** action inicial, certo? Vamos lá, beleza. Criei aqui. Vou pegar aqui a estrutura inicial aqui dessa action e vou dar um commit para a gente ver aqui a minha estrutura. Deixa eu abrir aqui o código, opa, deixa eu pegar aqui o código opa o código é esse esse código inicial aquilo do workflow vai estar disponível aí embaixo na plataforma mas o que eu tô fazendo aqui vamos lá vamos abrir aqui o código e ver exatamente o que eu fiz eu criei aqui um workflow beleza e nesse workflow eu vou verificar a versão do Python, vou verificar aqui qual a versão que eu tenho do Python, estou executando aqui a instalação do curl, certo? E executando aqui um curl com o Google, disparando ali na página do Google. Só que se você reparar, aqui beleza, estou executando aqui o Python e depois eu estou instalando o curl. Só que se você reparar, aqui beleza, estou executando aqui o Python e depois eu estou instalando o CURL.

**[02:48]** Só que aqui eu estou utilizando o APK, eu estou fazendo uma instalação do CURL na distribuição Alpine Linux. É diferente do Ubuntu que a gente está utilizando aqui como agente de execução então se eu executar esse cara vamos ver aqui o go to repository mas se eu executar esse cara aqui vai dar ruim porque porque executando ele nesse momento é eu não vou conseguir instalar o cão utilizando o apk porque porque esse cara ele está rodando no ubuntu ubuntu e eu tô fazendo aí a o gerenciamento de instalação utilizando gerenciador de pacotes do alpine ela já deu ruim e ele mostrou que a versão do python no caso é a 3 10 é ponto 12 mas aqui ele já deu erro porque não vai conseguir adicionar o curl porque eu estou utilizando o APK.

**[03:51]** Então agora eu quero mostrar para você como definir o meu agente de execução aqui ao invés de ser o Ubuntu ser um container utilizando uma imagem que tenha o Alpine. Primeiro, eu vou definir qual vai ser a imagem que eu vou utilizar para criar esse meu container. Então, eu vou vir aqui, deixa eu ver aqui, em hub.docker.com, e eu vou buscar aqui o Python, certo? aqui o Python, certo? Beleza? Aqui, ó, Python. E agora, vou dar uma olhada aqui nas tags, certo? E eu tenho aqui, ó, a 3.12.4, mas eu quero uma que tenha o Alpine. Então, eu vou vir aqui, ó, e vou buscar Alpine.

**[04:40]** Vamos ver aqui, 3.19, não, deixa eu ver aqui uma que tenha a versão do python é específica aqui cadê 3.8 não no caso que era superior que pelourar aqui a versão 3.10.14. Aqui, 3.10.14. Deixa eu pegar aqui. Aqui tem o Alpine. 3.10.14 e Alpine 20. Então, vai ser esse cara. Então, eu vou utilizar essa imagem aqui para criar o meu container. Então, eu volto aqui.

**[05:27]** E aqui no run zone eu não vou mudar nada. Porque o meu agente de execução tem que ser realmente Linux. No caso aqui o Ubuntu. Então não tem problema. Eu vou deixar esse cara. Só que eu vou adicionar aqui que eu vou utilizar um container. E aí eu vou vir aqui e definir a imagem. A imagem que eu vou utilizar para criar esse container. Que no caso aqui vai ser o Python 3.10.14-alpine 3.20. Então dessa forma, ao invés de utilizar que o ambiente o bumbum eu vou utilizar esse container então eu não altera que o ronzo onde novo não altera o ronzo eu preciso utilizar aqui é o meu agente como linux o bumbum do jeito é que pode colocar as outras versões. E aqui eu vou adicionar esse novo recurso, que é a declaração de uso de um container.

**[06:30]** E aí, só isso aqui já vai mudar o comportamento e eu vou estar rodando dentro do container com essa imagem. E se você quiser criar um ambiente com todos os pacotes, tudo que é necessário pra rodar a sua automação, cria uma imagem, disponibiliza ela e você vai colocar aqui dessa forma. Então, vamos lá. Vamos botar aqui containers, certo? E aí eu dou um commit e um push. E aí, agora eu vou vir aqui em actions e vou executar esse cara manualmente, certo? Vem aqui, aqui run workflow e aí beleza deixa eu atualizar aqui ó teste container vou executar de novo mas agora ele vai executar de uma forma diferente você vê que ele criou aqui o meu runner e agora aqui ó ele inicializa o container Eu declarei aqui o uso do container Ele vai pegar o container e agora ele vai executar tudo passo a passo E agora funcionou Por quê? Porque agora eu estou executando em um ambiente que tem realmente o Alpine Então se eu vir aqui em cima cima ele mudou a versão do Python está utilizando a 3.10.14 que é justamente a imagem que eu declarei como eu estou utilizando aqui o Alpine a minha imagem é baseada no Alpine, ele consegue executar aqui o APK e consegue executar aqui o CURL tranquilamente, então dessa forma eu mudei o meu agente de execução aqui do meu job

**[08:12]** então todo o meu job aqui declarado ao invés de ser executado no ubuntu latest ele vai ser executado aqui com um container baseado nessa imagem na documentação se você olhar aqui tem outros parâmetros que você pode adicionar por exemplo se você estiver trabalhando com um repositório privado você pode adicionar aqui ó as credenciais aqui do seu repositório. Se você tiver com a sua imagem lá no Elastic Container Registry ou no Azure Container Registry ou qualquer serviço de container registry que esteja privado a sua imagem, você pode colocar aqui a credencial sem problema nenhum.

**[09:04]** Inclusive, utilizando oando o Secret, por favor, boas práticas de segurança, você pode colocar aqui Secret sem problema nenhum, você pode definir aqui variáveis de ambiente, você pode expor portas, pode montar volumes, enfim, qualquer operação que você faça utilizando o Docker na sua máquina, você pode declarar também aqui no seu job para você criar ali o seu environment, você criar o seu ambiente de execução da forma que você realmente precisa. Então, é só você definir aqui, seguindo os parâmetros adicionais caso você precise e executar aqui que você vai ter o ambiente redondo com todos os requisitos que você precisa agora vamos ver como utilizar containers no lugar de actions não pegando ali o job inteiro mas simplesmente com uma só

---

← [Introdução](../m15-github-actions-e-containers/dp07-m15-a01-introducao.md) · [Container para Executar Jobs - Material](../m15-github-actions-e-containers/dp07-m15-a03-container-para-executar-jobs-material.md) →
