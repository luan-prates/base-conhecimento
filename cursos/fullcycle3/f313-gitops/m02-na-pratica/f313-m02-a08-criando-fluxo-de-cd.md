---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 8
titulo: "Criando fluxo de CD"
duracao: "12:47"
status: transcrita
conteudo_id: 9198
video_id: "e739808c-4d69-490f-9049-dd3ef8badb81"
temas: []
---

# Criando fluxo de CD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Iniciando com Kustomize](../m02-na-pratica/f313-m02-a07-iniciando-com-kustomize.md) · [Finalizando fluxo de CD](../m02-na-pratica/f313-m02-a09-finalizando-fluxo-de-cd.md) →

## Transcrição

**[00:00]** Bom pessoal, como eu falei para vocês, o Customize vai nos ajudar a fazer as alterações de versão, mas para fazer essas alterações de versão nós vamos precisar utilizar aqui o nosso GitHub, porque até agora aqui a gente só gerou uma imagem, agora o que nós vamos fazer, nós vamos gerar uma imagem e com essa imagem gerada, que é o que a gente fez, nós vamos editar esse arquivo e colocar a versão nova aqui, é somente isso que a gente precisa fazer e comitar, obviamente.

**[00:45]** Então toda vez que o nosso processo de CD é um commit, perceba que o nosso processo de CD, ele não vai acessar o nosso cluster Kubernetes, o nosso processo de CD, ele simplesmente é um commit no próprio repositório, ou pode ser em outro repositório. Galera, só para você saber, eu normalmente uso um outro repositório para fazer os commits, mas vamos lá então. Então o que nós vamos fazer nesse momento? Nós vamos voltar para esse arquivão aqui e nós vamos fazer algumas alterações agora aqui nesse cara. A primeira alteração, a primeira coisa que nós vamos ter que fazer é instalar o Customize aqui dentro para ele conseguir fazer essas mudanças que a gente está querendo.

**[01:35]** Então eu vou colocar aqui, Name, Setup, Customize e eu vou utilizar uses e aí eu tenho esse cara aqui, que ele faz essa mudança aqui também, só para você saber. E você vai ter acesso inclusive a esse repositório, então não tem problema. E daí eu vou colocar a versão aqui, o If, e daí a versão aqui para a gente que é o CustomizeVersion, que é o que eu estou utilizando e eu sei que está funcionando, é esse cara aqui. Então agora instalei o Customize, legal? Depois que eu instalar o Customize, o que eu vou fazer?

**[02:21]** Eu vou ter que alterar esse cara aqui, legal? Então vamos fazer isso agora. Então eu vou colocar aqui, Name, eu vou chamar ele de Update Kubernetes Resources. E aqui eu vou colocar, nem preciso, preciso colocar se não me engano uma variável de ambiente que ele pede, que é o nosso Docker Username, e o nosso Docker Username é o nosso Secret Docker Username, beleza?

**[03:10]** Agora nós vamos fazer o que? Nós vamos dar um run, e esse run, quando eu coloco um pipe, significa que eu consigo trabalhar com ele multiline. Então agora a primeira coisa que eu vou fazer vai ser o seguinte, eu vou pedir para ele entrar na nossa pasta do K8s, do Kubernetes. Primeira coisa que eu vou pedir para ele fazer. Segunda coisa que eu vou pedir para ele fazer vai ser o seguinte, Customize, Edit, Set Image, e aqui eu vou colocar GoServer é igual a, e aqui agora eu vou colocar aquela imagem aqui, Docker Username, por isso que eu estava querendo, eu precisava, tá?

**[03:59]** E agora eu vou colocar um GitOps FC, dois pontos, olha só agora, aquele nosso GitHub Char, legal? Então o que acontece aqui para a gente? Quando nós fizermos isso, ele vai fazer exatamente uma alteração daquela imagem, eu vou mostrar aqui para vocês, antes de a gente rodar ela lá, eu vou rodar aqui no meu computador exatamente esse mesmo comando, só para você entender, tá? Então vamos lá, eu vou dar um Enter, eu vou mudar aqui, em vez de GitHub Char, eu vou colocar qualquer coisa, tá? Eu vou colocar aqui, Nova Tag, e aqui o Docker Username, obviamente eu vou colocar Wesley Williams, tá?

**[04:54]** E quando eu fizer isso aqui, e obviamente, eu tenho que estar dentro da pasta do Kubernetes, vamos rodar, se eu entrar agora aqui no Customization.yaml, agora, peraí, quer ver documentos, peraí, pera um pouquinho galera aqui, pera um pouquinho que deu ruim, peraí, documento, aqui, Go Server, e ele está como Go Server, Go Server, eu vou deixar ele como Go Server, eu acho que é isso.

**[05:44]** Tá vendo que agora rolou aqui a nova tag? Se eu colocar XPTO, tá vendo que ele mudou aqui a minha tag para XPTO? Então essa aqui é a sacanagem, o Customize, com esse comando, ele vai mudar exatamente a tag que a gente está querendo da imagem, era isso que eu estava precisando, entendeu? Porque eu fazendo isso, e comitando, eu estou feliz da vida, entendeu? Por quê? Porque daí aquele meu agente, lembra que eu falei, ele vai perceber que teve uma alteração no Customize, ele vai lá e vai aplicar usando o Customize mesmo, tá?

**[06:31]** Então isso aqui que é o mais legal, então qualquer mudança que eu fizer, ele já consegue afetar aqui na hora para mim. Show de bola? Então vamos continuar galera, vamos continuar aqui, então eu dei esse set e ele funcionou, e agora por último, e não menos importante, eu tenho que fazer um commit, porque eu tenho que comitar essa alteração no meu Customize, então eu vou dar um aqui, um commit, e nesse meu commit eu também vou dar um run, e agora vai ficar fácil, eu tenho até aqui para gente o comando meio que pronto, porque é um git config menos menos local user, aeste é um github, e agora eu vou dar um git commit menos am, eu vou chamar de bump docker version aqui para a gente.

**[07:34]** Então quando a gente fizer isso, nós vamos simplesmente fazer um commit aqui para mim, mas apenas fazer um commit não é o suficiente, por quê? Porque eu estou comitando nessa massa, mas eu tenho que fazer o push para o repositório, então isso aí que é um ponto extremamente importante também aqui para a gente, eu tenho que fazer um push para o nosso repositório, se não, não funciona também, então como que eu vou fazer? Eu vou fazer o seguinte, menos name push, e tem um cara, uma action, que é chamada essa action aqui tá galera, essa action faz a gente conseguir dar um push, daí eu dou um github underline token, tem que passar um if, github underline token, e daí a gente tem o secret do nosso token do github, somente para você saber, todo mundo tem esse secret por padrão, e eu tenho aqui repository, e aqui eu tenho que falar qual que é o meu repositório de forma geral, e o meu repositório aqui nesse meu caso, ele é o, vamos lá, dev full cycle, esse cara aqui, show de bola?

**[09:13]** Então quando eu fizer isso, ele vai fazer o push aqui para mim, e quando ele fizer o push, simplesmente eu vou estar feliz e contente, porque ele vai fazer a alteração no arquivo do customize, que é o que eu estava querendo, legal? Eu vou voltar isso aqui para new tag, e nós já temos essa parte de cd pronta, legal? Então o nosso próximo passo agora é o que? É rodar esse cara lá no nosso repositório. Então vamos ver o que vai acontecer, vou dar um git de ponto, git commit-m cd, git push origin main, perceba que ele só mexeu, adicionou só 3 arquivos, e ele vai mandar para o main, eu não sei se você percebeu, mas toda hora que manda para o main, ele roda, quando eu der um push ele vai rodar, e talvez ele fique rodando para sempre, mas depois a gente ajusta isso.

**[10:24]** Eu vou dar um enter aqui, maravilha, subi meu repositório, recebeu o k8s aqui, agora eu vou aqui no actions, e agora ele vai começar a rodar aqui para a gente, legal? E eu acho que tem alguma coisa errada galera, só ver uma coisa, ele está dando um build, ele não pegou a alteração do meu cd, git add.github, ah, porque eu entrei na pasta errada galera, eu tenho que sair um nível, e agora eu vou colocar, git push origin main, deu ruim, agora sim, é esse cara aqui, legal?

**[11:28]** Então vamos lá, porque esse cara aqui vai ter que estar com todos aqueles jobs ali para a gente conseguir trabalhar, check out, build, setup customize, commit, push, aqui para a gente. Então ele vai ter que seguir todos esses passos aqui para a gente, então vamos aguardar aqui mais esses minutinhos e vamos ver o que vai rolar meu povo. Dá uma ansiedade ficar aguardando aqui, mas o nosso único objetivo, e é isso que eu quero que você tenha em mente, o nosso único objetivo aqui são dois, são dois objetivos, um fazer o push da imagem e outro alterar o arquivo customize com a versão nova da imagem, são dois objetivos, se a gente conseguir fazer isso a gente está feliz, ele não conseguiu fazer o push por algum motivo, o nosso github token não está vindo, então acho que eu tenho que pegar ele e gerar ele mesmo, mas vamos fazer o seguinte, para esse vídeo não ficar gigante, a gente ajusta isso aí no nosso próximo vídeo, tá bom?

**[12:46]** Então vamos nessa.

---

← [Iniciando com Kustomize](../m02-na-pratica/f313-m02-a07-iniciando-com-kustomize.md) · [Finalizando fluxo de CD](../m02-na-pratica/f313-m02-a09-finalizando-fluxo-de-cd.md) →
