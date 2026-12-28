---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Iniciando com Kubernetes"
aula: 5
titulo: "Criando cluster multi node"
duracao: "09:11"
status: transcrita
conteudo_id: 6845
video_id: "a66e11cb-a591-440c-a26b-6ece8355a130"
temas: []
---

# Criando cluster multi node

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Iniciando com Kubernetes](f305-m02-iniciando-com-kubernetes.md)

← [Criando primeiro cluster com Kind](../m02-iniciando-com-kubernetes/f305-m02-a04-criando-primeiro-cluster-com-kind.md) · [Mudança de contexto e extensão do VSCod](../m02-iniciando-com-kubernetes/f305-m02-a06-mudanca-de-contexto-e-extensao-do-vscod.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a parada é a seguinte, nós já temos aqui o Kubernetes funcionando com apenas um Node. O que eu quero fazer agora, no final das contas, é fazer o mesmo processo que a gente fez até o momento, mas adicionar um novo Node. Como que eu vou fazer aqui nesse momento? Assim a gente aproveita e manja um pouco mais dos comandos aqui do Kind. Se eu digitar Kind aqui, você vai perceber que eu tenho create, delete e get, legal? Então a primeira coisa que eu preciso saber é, eu quero deletar esse cara que eu acabei de criar, mas para eu deletar eu tenho que saber qual cara eu quero deletar. Então eu vou fazer o seguinte, kind get clusters, e ele vai mostrar todos os clusters que eu tenho criado utilizando o Kind. E ele vai falar, você tem um cluster chamado de Kind, você percebeu que quando eu dei um kind create cluster, eu não falei nenhum nome, então o nome padrão que ele vai utilizar é Kind. Então já que eu sei que eu tenho um cluster chamado Kind, agora sim eu posso dar um kind delete cluster Kind.

**[01:17]** Opa! Kind delete clusters Kind, é clusters tá? E esse Kind aqui é porque a gente tem esse nome. Maravilha? Então agora se eu der um kind get clusters, não vai aparecer nenhum cluster. Se eu der um docker ps, não vai aparecer nenhum contêiner rodando, porque eu matei esse camarada. Agora galera, a parada é o seguinte, eu quero criar mais nós no meu cluster, então o que eu vou fazer nesse momento? Eu vou criar um arquivinho aqui, eu vou até criar uma pasta chamada de K8S. Por que K8S? Porque é o apelido do Kubernetes, eu tenho um K, aí eu tenho oito caracteres, eu tenho S, então é por isso K8S.

**[02:07]** Toda vez que eu falar K8S, você sabe que eu tô falando do Kubernetes. Então eu vou criar um arquivinho aqui chamado de kind.yml. Esse kind.yml aqui, ele vai ser um arquivo que a gente vai definir como que vai ser criado o nosso cluster. Legal? Então isso aqui é importante, então eu vou criar aqui a seguinte parada, eu vou colocar kind dois pontos cluster, vou colocar sim api version dois pontos. Isso aqui é do kind, tá galera? é kind.x-k8s.io barra v1 alfa 4. Legal? Então essa aqui é a API version, essa API version basicamente é como que o kind, e qual é a API que o kind vai se conectar para conseguir gerar esse comando. Então é kind.x-k8s.io barra v1 alfa 4. Agora aqui a parada é bem simples, eu vou simplesmente colocar assim, nodes, e aqui eu vou colocar row. Row é o papel que esse node vai ter, qual que é a função que esse cara vai exercer aqui pra gente. Nesse caso eu vou falar que esse cara ele vai ser um control plane, ou seja, ele vai ser um cara que vai ser vai gerenciar o nosso kubernetes, é o nosso master ali do kubernetes. E agora eu quero por exemplo colocar um row aqui o worker, outro row

**[03:50]** aqui o worker aqui pra mim. Então esse meu cluster ele vai ter três nodes, um control plane e dois workers. Eu vou adicionar mais um worker aqui, vai. Maravilha, então agora eu tenho um control plane e três workers aqui. Wesley, como que você consegue agora fazer esse cara trabalhar? De onde que você está tirando isso? Olha só, eu sempre gosto, galera, de mostrar aonde que eu tenho e eu tiro essas informações, eu não estou inventando essa parada, tá. Se você for aqui em configuration, deixa eu dar uma olhada aqui, se eu for em configuration, cluster wide options, runtime, nodes, nodes com control plane e eu posso colocar basicamente isso que eu acabei de mostrar aqui pra vocês.

**[04:52]** Beleza? Então essa aqui é uma opção de como que você consegue trabalhar com kind. Então ele sempre vai dar essas opções pra você conseguir utilizar. Legal? Agora a grande sacada é que você vai fazer o seguinte, você vai dar um kind create cluster, menos menos config e você vai passar o arquivo yaml que você acabou de criar. Então vamos fazer isso com aqui, tá, porque eu quero mostrar. Então perceba galera, que uma das coisas que normalmente eu gosto de fazer é em alguns pontos e mostrando pra você aonde você consegue achar determinada documentação, assim você não fica dependente apenas do que eu estou passando aqui. Legal? Então vamos lá, eu vou dar um kind create cluster, tá, esse é o comando, kind create cluster e aqui eu vou dar menos menos config é igual a k8s barra kind.yaml, espero que ele funcione dessa forma aqui. Mas uma outra parada que eu quero fazer aqui, eu quero dar um nome do meu cluster, pra ele não ficar chamado kind. Então eu vou colocar aqui ó, menos menos name é igual a fullcycle e eu vou dar um enter, vamos ver o que vai rolar.

**[06:15]** Olha só a diferença que está acontecendo agora, ele está dando aqui creating cluster fullcycle, legal? Aí ele vai estar preparando os meus nodes, mas olha só que coisa interessante. Agora eu tenho quatro caixinhas, porque eu tenho quatro nós, eu tenho um control plane e mais três workers rodando aqui pra mim. Então isso aqui galera faz uma diferença, porque a gente vai testar algumas coisas aqui no kubernetes e é preferível que nós tenhamos mais de um node. Lembrando sempre galera, quando você for trabalhar com kubernetes em produção, você vai ter aí no mínimo no mínimo três nodes. E se você quiser manter um ambiente realmente resiliente etc, você vai ter que ter no mínimo um kubernetes que tenha múltiplos masters, um kubernetes multimassa, um kubernetes com mais control planes, que esses caras, se um master cair, o seu kubernetes continua funcionando.

**[07:23]** Mas isso aqui é detalhe nesse momento, inclusive tudo que nós formos ver aqui no nosso curso, quando nós formos colocar algo em produção, nós vamos utilizar o kubernetes gerenciado, não o premise. Então, esse gerenciamento é feito pelas nuvens, como o Azure, o Google Cloud ou também com o AWS, legal? Agora, novamente ele mandou aquela nossa mensagem, kube cluster info, menos menos context, kind full cycle. Então perceba agora que nós temos um novo cluster criado, mas diferente de ser kind, como da outra vez, a gente tem kind full cycle porque esse é o nome que a gente está dando aqui para o camarada. Então eu vou selecionar aqui e eu vou botar para rodar. Vou colocar aqui o meu kubectl, ele vai apontar para esse cara, tudo certinho como da última vez.

**[08:23]** Se eu chegar aqui e dar um docker pass, você vai ver aqui que eu tenho quatro containers rodando e se eu der um kubectl get nodes, você vai ver agora que eu tenho quatro nodes rodando aqui no meu kubernetes, todos ready, mas um desse cara aqui é o master. Maravilha? Galera, com isso aqui, a gente já vai conseguir começar a trabalhar aí com o nosso querido kubernetes. No nosso próximo vídeo eu só vou querer dar uma dica aqui para você, para facilitar um pouco a sua vida nessa história de mudanças de cluster. Maravilha? Um grande abraço, a gente se vê no próximo vídeo.

---

← [Criando primeiro cluster com Kind](../m02-iniciando-com-kubernetes/f305-m02-a04-criando-primeiro-cluster-com-kind.md) · [Mudança de contexto e extensão do VSCod](../m02-iniciando-com-kubernetes/f305-m02-a06-mudanca-de-contexto-e-extensao-do-vscod.md) →
