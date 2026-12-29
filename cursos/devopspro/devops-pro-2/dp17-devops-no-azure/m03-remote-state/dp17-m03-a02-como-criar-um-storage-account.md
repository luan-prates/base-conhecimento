---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Remote State"
aula: 2
titulo: "Como criar um Storage Account"
duracao: "09:30"
status: transcrita
conteudo_id: 1165
video_id: "bc904d5c-a03b-477b-9ca2-e6b7983d22b9"
temas: []
---

# Como criar um Storage Account

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Remote State](dp17-m03-remote-state.md)

← [Introdução](../m03-remote-state/dp17-m03-a01-introducao.md) · [Criação via Azure CLI](../m03-remote-state/dp17-m03-a03-criacao-via-azure-cli.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos começar a utilizar aqui o Azure Blob Storage para armazenar arquivos e também trabalhar com o Terraform. Eu tenho duas formas de criar o meu Storage Account, o meu container com o Azure Blob Storage. Eu posso utilizar a interface web, ir lá no navegador, entrar no portal do Azure e criar, ou eu posso utilizar também ferramenta Série I. Então eu vou mostrar para você aqui as duas formas de criação, fechado? entrar no portal do Azure e criar, ou eu posso utilizar também ferramenta Série I. Então, eu vou mostrar para você aqui as duas formas de criação, fechado? Então, vamos lá. Eu vou compartilhar aqui a minha tela. E o primeiro passo é estar aqui no painel do Azure, né? Estar aqui na minha conta para poder criar aqui os meus recursos. Então, para criar o meu Storage Account, eu posso vir aqui, em All Services, e aí eu tenho aqui, cadê a parte de Storage, e eu tenho o meu Storage Account aqui, ou eu posso procurar aqui, Storage Account, e aí eu posso criar daqui direto então eu no meu painel aqui com história de account vai estar aparecendo todos os meus história de account criados no caso aqui eu não tenho nenhum eu vou vir aqui em cliente para criar um história de account eu preciso selecionar qual é a minha subscription.

**[01:25]** Posso utilizar aqui o uso pessoal, Azure Subscription ou a assinatura do Visual Studio Enterprise. No seu caso, é provável que só apareça um, o uso pessoal ou o nome que você colocou. Eu vou utilizar aqui a assinatura do Visual Studio Enterprise. E como qualquer serviço no Azure, eu preciso vincular ele a um resource group aqui no caso não tem nenhum resource group eu vou criar um aqui do zero também no caso eu vou criar aqui é o aula é resource group aula RG um OK, ele vai criar aqui para mim. Beleza. Eu preciso definir aqui o meu Storage Account Name. E aí eu vou definir aqui o Storage Account Name como aula TF, certo?

**[02:18]** E aí é importante que esse cara tenha um nome único, porque ele vai ficar exposto, eu vou poder acessar e aí ele precisa ter um nome único. Eu depois vou selecionar aqui a região, qual região que eu vou trabalhar, vou deixar aqui o Istio S2 mesmo, não tem problema nenhum, poderia colocar aqui outro, poderia colocar aqui no Brasil se eu quisesse cadê cadê tá aqui ó eu poderia colocar aqui por exemplo aqui ó no Brasil salvo se eu quisesse na mais lembrando que você vai pagar mais por isso então não vou deixar eu vou definir aqui qual vai ser o serviço primário e aí no caso vai ser aqui o Azure blob storage na poderia trabalhar com a juíza e outros aqui no caso eu vou trabalhar com o blob storage eu vou definir também aqui é qual vai ser o tipo não se é o standard ou premium na performance dele lembrando que o premium ele tem uma latência menor ele tem ali mais recursos mas ele é mais caro no caso aqui eu vou trabalhar com o standard certo eu posso definir aqui a redundância se eu quero redundância por zona se eu quero por região e por aí vai. No caso aqui, eu vou colocar local mesmo, não vou querer redundância.

**[03:48]** Lembrando que quando eu trabalho dessa forma, eu tenho menos disponibilidade aqui do meu... dos meus objetos, do meu storage. E aí, beleza. Eu vou vir aqui e vou executar o review e create. E aí ele vai ver eu vou vir aqui e vou executar o review e create. E aí ele vai verificar aqui, vai validar todas as configurações que eu coloquei e vai ver se está tudo certo. Está tudo certo, beleza. Eu venho aqui agora e dou um create. E aí ele vai inicializar aqui a criação do meu do meu Stories esse processo demora um pouquinho ele não é ali imediato não história de demora aqui um pouquinho mas é bem rápido então eu vou esperar ele acabar aqui para voltar para o vídeo então aqui ó ele terminou de criar o meu storage account, eu posso vir aqui ó, em go to resource, e aí eu vou entrar no painel desse storage account do aula TF que eu acabei de criar.

**[04:53]** E aí beleza, já posso subir meus arquivos aqui, tá tudo certo? Não, não por quê? Porque eu criei o meu storage account, Agora eu preciso criar o meu container para poder armazenar os meus objetos, os meus arquivos no Azure Web Storage. E aí, para isso, você dá uma olhada aqui embaixo. Eu tenho aqui, data storage. E aí eu tenho tables, queers, fileshares e containers. Eu não vou entrar aqui em detalhes dos outros três, a gente vai criar aqui com o container. A gente vai usar aqui o container para criar aqui, o container para armazenar os nossos arquivos, os nossos objetos. E aí, eu tenho aqui um já criado para armazenamento de logs e tenho aqui a opção para criar mais um container.

**[05:44]** No caso, é o que eu vou fazer. Eu vou criar aqui o container tfstate para armazenar aqui o estado do terraform. E aí eu posso vir aqui e criar esse container. E aí, beleza. Ele foi criado aqui. Se eu entrar nele nesse momento, ele diz que eu não estou autorizado a executar operações, porque eu não tenho aqui habilitado o acesso público a esse container, o acesso público de forma anônima. Eu preciso habilitar isso. E aí, para isso, eu venho aqui, Storage Accounts, no meu Storage Account, vou vir aqui, Azure Subscription, que é o meu Azure Subscription, onde eu armazenei, deixa eu ver aqui, ah não, está aqui, Assinatura Visual Studio.

**[06:41]** Tem que botar correto, faz certo que dá certo. E aí, se eu vir aqui eu vou voltar pro meu painel e se eu vir aqui embaixo, eu tenho o Bob Anonymous Access, tá desabilitado eu tenho que vir aqui e habilitar esse cara, pra isso eu clico aqui, tem configuração e aí eu dou aqui um Enable, vou habilitar aqui o acesso anônimo. E aí, beleza. Dou um save. Ok. Ele vai voltar lá para o painel. Ou melhor, posso voltar aqui em overview. Ele vai estar aqui como disable. Mas se você der um refresh aqui. Apertar um F5. E aí, no caso, eu vou autenticar aqui de novo. Porque inspirou. Mas se você der um F5 e aí no caso eu vou autenticar aqui de novo mas quem esperou mas se você der um F5 aqui ele vai ver ó tá habilitado então se não aparecer é só você dá um refresh aí na sua tela que ele altera aqui o estado e aí agora eu vou vir aqui em containers certo e eu posso vir aqui em containers, certo? E eu posso vir aqui, ó, de novo no TF State e, olha lá, ó.

**[07:49]** Agora eu vou ter aqui o acesso. Eu posso também mudar aqui o access level, certo? Posso botar aqui, ó, por exemplo, para dar esse acesso, né? Aqui em change access level, eu vou deixar aqui em container certo e aí agora beleza eu consigo visualizar aqui sem problema nenhum posso fazer um upload de um arquivo deixa eu pegar aqui um arquivo pronto tem aqui o arquivo não vir aqui em browser Fires aí tem aqui ó x-wing e aí eu vou fazer o upload aqui dessa foto. Ele vai subir aqui e ele vai ficar disponível aqui dentro do meu container. Então, aqui eu criei um Azure Blob Storage, um container onde eu consigo armazenar os meus object files, minhas fotos, meus vídeos, meus backups e por aí vai. No no caso a gente vai trabalhar aqui com o estado do terraforme agora eu vou fazer o seguinte eu vou ver aqui em resource groups e eu vou deletar esse resource group do do storage account que eu acabei de criar por quê? porque eu quero mostrar pra você agora como fazer via linha de comando então eu vou vir aqui resource group, vou deletar esse cara, certo?

**[09:12]** beleza, ele vai avisar que eu vou deletar aqui esse serviço, beleza, é isso mesmo que eu quero deleto aqui ok, e deixa ele terminar aqui de deletar, e eu vou mostrar pra você como fazer aqui via linha de comando então deixa ele terminar aqui de deletar E eu vou mostrar para você como fazer aqui via linha de comando Então deixa ele terminar aqui e eu vou cortar e a gente volta

---

← [Introdução](../m03-remote-state/dp17-m03-a01-introducao.md) · [Criação via Azure CLI](../m03-remote-state/dp17-m03-a03-criacao-via-azure-cli.md) →
