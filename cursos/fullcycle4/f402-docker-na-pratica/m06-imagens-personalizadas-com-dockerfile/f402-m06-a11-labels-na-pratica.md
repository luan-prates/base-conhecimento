---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Imagens personalizadas com Dockerfile"
aula: 11
titulo: "Labels na prática"
duracao: "06:10"
status: transcrita
conteudo_id: 14628
video_id: "f190c0bb-c5d7-4ea9-8bf1-d5dc9387ac2e"
temas: []
---

# Labels na prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Imagens personalizadas com Dockerfile](f402-m06-imagens-personalizadas-com-dockerfile.md)

← [ENTRYPOINT vs CMD](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a10-entrypoint-vs-cmd.md) · [Imagines base e filhas com ONBUILD](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a12-imagines-base-e-filhas-com-onbuild.md) →

## Transcrição revisada pela plataforma

Para a gente finalizar com chave de ouro essa parte de imagens, eu quero falar de um recurso que a gente não vê de uma forma tão expressiva, mas ele é extremamente útil, principalmente depois que você vai trabalhar com orquestração de containers no Kubernetes, ou até mesmo quando você vai utilizar imagens que precisam pegar configurações de telemetria ou qualquer sistema que vai executar aquela sua imagem e precisa de informações adicionais para tomar alguma decisão. Esse recurso é chamado de labels.

Esse recurso de labels é tão importante que é utilizado em servidores, no Kubernetes e em diversos aspectos, no Prometheus. Eu quero que você entenda como uma label funciona. Basicamente, label é uma forma de agrupar metadados que podem ser utilizados como base para mudar o comportamento da sua aplicação ou para organizar a aplicação que vai rodar o seu container. 

Para entender como funciona uma label, vamos imaginar que eu vou criar uma label aqui, então a gente escreve label e, nessa label, eu vou colocar que a maintainer – ele está pegando aqui saravanan – vou colocar “maintainer Wesley”. Assim, eu consigo ter a informação de que quem está mantendo esse pacote é Wesley. Eu posso colocar também, e depois você pode ir aumentando as labels, criando várias opções ou, normalmente, muitas pessoas gostam de fazer isso por linha, podendo colocar o e-mail dessa pessoa, XPTO, mas não é só para documentar quem fez essa imagem; você pode usar isso, inclusive, para pegar todas as imagens destinadas à produção. O que eu posso fazer? Eu posso definir a label 'env:' desse container e marcar ele como 'production'. Assim, eu sei que aquela imagem é específica para produção. Por exemplo, se você analisar o Traffic, o Prometheus ou o Kubernetes, esses sistemas leem as labels do seu container para tomar várias decisões, como, por exemplo, habilitar o Traffic para fazer o roteamento das aplicações. Como isso funciona? Ele possui uma label, que é 'Traffic Enabled Go True'. Essa é uma label a mais que a própria aplicação, os gerenciadores e os orquestradores podem usar como informação ou metadados. Essas informações são extremamente valiosas quando você quer que terceiros – sejam orquestradores, outras aplicações ou a própria aplicação – tenham acesso a esses metadados e possam alterar o comportamento em tempo de execução.

Agora, como eu sei quais labels existem nas minhas máquinas, ou no meu container? A questão é a seguinte: deixa eu dar um build nessa imagem novamente. Ela vai ser gerada de novo, tudo certo. O que acontece agora? Se eu rodar um comando do docker – acho que é o 'inspect', como no exemplo 'Wesley Williams/bar docker golang example' – lá aparecem os layers da minha imagem e, se você reparar, tem as labels que foram configuradas para mim. Essa informação é extremamente útil e me ajuda até a filtrar as aplicações quando eu rodo um comando docker."

Por exemplo, eu dar um run nessa minha aplicação. Se eu chegar aqui, dar um docker ps, a gente vai ver essa nossa aplicação rodar. Mas eu poderia dar um docker ps - - filter. E agora, nesse filtro, eu posso colocar, eu quero filtrar por label, onde, nesse meu caso, a variável de ambiente é igual a production. Será que é assim que funciona? Acredito que não. Tem que tirar essas aspas aqui. Acho que é isso. A label equivale ao env, ou seja, production. E veja só: ela trouxe os dados. Se eu definir o env como "dev", ele não encontra nenhuma imagem, porque não tenho nenhuma com env definido como desenvolvimento. Assim, o próprio Docker utiliza essas informações para você gerenciar tudo no dia a dia. Então, fique atento a essa parte de labels, ela é muito importante.

Por fim, pessoal, vou gravar outro vídeo para não misturar assuntos. Nele, falarei sobre um recurso que, embora não seja muito usado por muitos, faz uma baita diferença quando você reutiliza uma imagem. Ou seja, usar a imagem de uma imagem.

## Transcrição

**[00:00]** Bom, pessoal, para a gente finalizar com chave de ouro essa parte de imagens, eu quero falar de um recurso que a gente não vê de uma forma tão expressiva, mas ele é extremamente útil, principalmente depois que você vai trabalhar ali com orquestração de containers no Kubernetes, ou até mesmo quando você vai utilizar imagens que precisam pegar configurações de telemetria ou qualquer sistema que vai executar aquela sua imagem e precisa de informações adicionais para tomar alguma decisão, tá? E esse recurso, ele é chamado de labels, tá? Esse recurso de labels, ele é tão importante que isso é utilizado em servidores, é utilizado no Kubernetes, ele é utilizado em diversos aspectos, no Prometheus.

**[00:48]** Então, eu quero que você entenda como é que uma label funciona, tá? Basicamente, label é uma forma de você agrupar metadados que podem ser utilizados como base para mudar o comportamento da sua aplicação ou para conseguir fazer a organização da aplicação que vai rodar o seu container. Como assim? Vamos lá. Como é que funciona uma label? Vamos imaginar que eu vou criar uma label aqui, então a gente escreve aqui label e nessa label aqui eu vou colocar assim que a maintainer, ele está pegando aqui Cerevan colocar assim que a maintainer, ele está pegando aqui, Cerevan, vou colocar aqui maintainer Wesley. Então, aqui eu consigo ter informação que quem está mantendo esse pacote é Wesley. Eu posso colocar também, e depois aqui você pode ir aumentando as labels, você pode ir criando várias opções ou normalmente muitas pessoas gostam de fazer isso aqui por linha, que aqui e velho então eu posso colocar o e-mail dessa pessoa, XPTO mas não é só para você documentar quem fez essa imagem, você pode utilizar isso, inclusive para você, por exemplo eu quero pegar todas as imagens que elas são pra produção.

**[02:09]** Então, o que eu posso fazer? Eu posso colocar a label do environment desse cara, e eu posso colocar esse cara aqui, a production. Então, eu sei que essa imagem é uma imagem específica aqui pra produção. Por exemplo, se você pegar, por exemplo, o Traffic, se você pegar o Prometheus, se você pegar o Kubernetes, esses caras vão ler as labels do seu container para tomar diversos tipos de decisão. Por exemplo, como que eu habilito o Traffic para fazer roteamentos das minhas aplicações. Como que ele funciona? Sei lá, ele tem uma label ali dele, que é Traffic Enabled Go True.

**[02:55]** Então, essa aqui é mais uma label que a própria aplicação, os próprios gerenciadores, os orquestradores, podem utilizar essas labels como informação, né, ou metadados para que sejam utilizados. Então, isso aí são informações extremamente valiosas quando você quer que terceiros, né, principalmente orquestradores, aplicações, ou a própria aplicação tentar ter acesso a essas labels, esses metadados, para ela mudar o comportamento ali em tempo de execução. Agora, como eu sei quais são as labels que existem ali nas minhas máquinas, na minha máquina, no meu container?

**[03:43]** Então, a parada é o seguinte. Deixa eu dar o build novamente nessa imagem. Ele vai gerar a imagem novamente, tudo bem. E maravilha. O que acontece agora? Se eu der um docker, eu acho que é inspect, Wesley Williams barra docker golang example. Olha só. Aqui tem os layers da minha imagem, tudo mais, mas olha só se você perceber, eu tenho aqui labels que elas foram construídas aqui para mim. Então, essa informação é extremamente útil e ela inclusive me ajuda a filtrar até as aplicações, até na hora de você dar um docker ps.

**[04:39]** Por exemplo, deixa eu dar um run nessa minha aplicação. Aí se eu chegar aqui, dar um docker ps, a gente vai ver essa nossa aplicação rodar. Mas eu poderia dar um docker ps menos menos filter. E agora nesse filtro eu posso colocar, eu quero filtrar por label, onde nesse meu caso a variável de ambiente é igual a production. Será que é assim que funciona? Acho que não. Tem que tirar essas aspas aqui. Eu acho que é isso. Label é igual a env, é igual a production. E trouxe. Está vendo? Então, aqui, ele está trazendo esse cara. Se eu colocar env como dev, vamos ver se ele vai achar, não trouxe nenhuma imagem, porque eu não tenho nenhum com Envy igual ao desenvolvimento. Então, o próprio Docker consegue utilizar essas informações pra que você consiga brincar com toda essa parada no dia a dia, tá? Então, fica ligado com isso, porque essa parte de labels, ela é importante.

**[05:47]** Por último, pessoal, eu vou gravar isso no outro vídeo, tá? Somente pra não ficar misturando diversos assuntos no mesmo vídeo, eu vou falar sobre um recurso também que não é tão usado por muitas pessoas, mas que faz a diferença pra caramba quando você vai reutilizar uma imagem. Ou seja, usar a imagem de uma

---

← [ENTRYPOINT vs CMD](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a10-entrypoint-vs-cmd.md) · [Imagines base e filhas com ONBUILD](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a12-imagines-base-e-filhas-com-onbuild.md) →
