---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciamento de Recursos da sua Aplicação e dos Ambientes"
aula: 5
titulo: "LimitRange"
duracao: "13:33"
status: transcrita
conteudo_id: 121
video_id: "da6d733f-a7a0-4b25-8543-f163fd92df89"
temas: []
---

# LimitRange

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciamento de Recursos da sua Aplicação e dos Ambientes](dp15-m15-gerenciamento-de-recursos-da-sua.md)

← [Resources na nossa Aplicação](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a04-resources-na-nossa-aplicacao.md) · [Resource Quota](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a06-resource-quota.md) →

## Transcrição

**[00:00]** Legal, agora você sabe a importância de trabalhar com resource, seja para proteger a sua aplicação em relação ao consumo de recursos, ou até o seu cluster Kubernetes para não ter aí uma fatalidade total de estouro de recursos. Mas o que acontece se o meu desenvolvedor, o meu profissional que está trabalhando, implementando esse manifesto no meu cluster Kubernetes, esquecer de colocar esse resource. Não tiver a definição de resource dentro dos meus objetos, nos arquivos de manifesto. Isso é um problema, porque se você não setar o resource, vai acontecer justamente o que eu falei. O HPA não vai funcionar, eu vou ter o risco de consumir mais do que eu deveria.

**[00:54]** Então, eu tenho que me blindar disso. Eu tenho que proteger o meu cluster Kubernetes para que isso não aconteça. E uma das formas de fazer isso é utilizar um outro recurso no Kubernetes que é o Limit Range. O Limit Range ele funciona validando o meu manifesto antes de aplicar. Ele faz o processo ele participa do processo de admissão de um objeto no meu cluster Kubernetes. Lembra que eu falei lá atrás que eu tenho um kubescheduler e que o kubescheduler analisa o manifesto para ver onde vai ser aplicado, em qual nó? Pois é, antes disso, também passa por um processo de admissão, onde eu vejo se todo esse manifesto está válido e posso aplicar.

**[01:44]** O meu objeto limit range passa a fazer parte dessa admissão ele vai olhar especificação do pode e vai analisar se os containers dentro dele ou até o pode seguem essa regra definida no limite range por exemplo máximo de consumo de CPU máximo de memória que eu posso definir tem um mínimo também eu posso colocar lá, olha, cada container tem que ter uma quantidade mínima de recurso para poder ser executado, e eu ainda posso botar valores default porque caso não tenha eu não preciso barrar a criação desse objeto no meu Cushion Kubernetes eu posso falar, olha, se não tiver valor definido, eu vou aplicar esse valor padrão aqui, seja no valor mínimo de request, quanto no valor de limite lá, o meu default.

**[02:35]** Então, vamos pegar aqui, ó, esse exemplo aqui do Nginx. Você vê que ele não tem ressource nenhum. Se eu pegar agora e aplicar em esse objeto do meu cluster Kubernetes, ele vai entrar sem recurso nenhum, vai estar com request indefinido. Vamos dar uma olhada. CUBCTL, apply, menos F, deployment, nada diferente também que a gente já não viu. deployment nada diferente também que a gente já não viu obctl describe pod nginx vamos ver aqui não tem aqui nada referente a resource porque eu não defini não tem definição então ele não vai aplicar regras de ressurce só que agora eu quero configurar um limite range para justamente definir essas regras padrões aqui esse cara aqui quando for aplicado sem nada eu crie uma regra padrão baseado no meu limite range e também vou colocar aqui o mínimo e o máximo que eu posso colocar em um container dentro de um pod aí assim quando eu aplicar esse meu esse meu manifesto caso eu esteja consumindo mais do que devo ele nem vai ser esquedulado, ele nem vai ser agendado para ser executado no kubernetes. Então vamos criar aqui o nosso limit range, deixa eu acertar aqui que eu fiz besteira,

**[04:16]** conferir aqui tá certo. Vamos lá, vou criar aqui o meu arquivo manifesto com o meu limit range.yml e aqui mesma coisa api version no caso é o v1 o kind é o limit-range, metadata eu vou utilizar aqui name-limit-container e eu vou especificar aqui, o meu SPEC vai ser o LIMITS memory eu vou usar 150 e aqui eu vou setar também o default vou botar aqui o CPU

**[06:07]** e a memória então o default vai ser 250 e de memória eu vou colocar 64 opa, 64 não 128 se eu colocasse aqui 64, ele já não ia deixar por conta aqui do meu mínimo, então beleza e aqui eu vou botar 150 e aqui o mínimo vou botar 100 beleza o que eu fiz aqui? vou botar aqui o type, o type pode ser container, precedente volume, eu posso também limitar recurso de volume e o pod, aqui noranger o pod inteiro, iria pegar todos os recursos dos containers dentro do pod e somar.

**[07:29]** Mas aqui no caso é container, então eu estou trabalhando de forma individual para cada container dentro do pod. Beleza, criei aqui, está tudo certo. Vou aplicar esse cara, mas antes vamos só dar uma olhada aqui no manifesto. Aqui eu estou definindo o limite. Aqui eu estou definindo o limite e estou falando, olha, o máximo aceitado é 800 e 900. 800 de CPU e 900 de memória. O mínimo é 150 de CPU e 99 de memória o mínimo é 150 de CPU e 99 de memória e caso não tenha definição dentro do meu manifesto o default o limite default vai ser 250 memória 128 e o request que é o mínimo vai ser 150 e memória 100 então vamos aplicar esse cara kubectl apply menos f emit range apliquei kubectl get pods aqui ó, meu pod não foi alterado vamos dar uma olhada aqui cubo ctr describe pod cadê Vamos dar uma olhada.

**[09:03]** Resource. Aqui, por enquanto, nada de alteração. Isso por quê? Por que não teve alteração? Porque, como eu falei antes, o Limit Range afeta o processo de admissão. É quando eu estou aplicando o manifesto. Então, esse pod, esse deployment que já foi aplicado, não surte efeito nenhum. Porque esse cara já está rodando, ele já está ali no processo de execução. Então, para poder testar esse cara, vamos deletar o que a gente tem agora. Que é o "-f deployment", beleza, delete, kubectl, apply-f, deployment, agora eu apliquei novamente, vamos dar uma olhada, kubectl, get pods, já está rodando, vamos dar uma olhada aqui, kubectl, describe pod, Vamos lá em cima.

**[10:06]** Aqui, ó. Agora, eu tenho definido justamente, ó. Meu limite 250, 128. Que é exatamente o que a gente tem aqui. Deixa eu compartilhar aqui, dividir essa tela aqui, ó. Meu default. Opa. Ó, meu default está aqui. De limite. dividir essa tela que o meu de fogo o pa o meu de folta aqui de mim e o meu request 150 e 100 então ele aplicou que o valor padrão agora deixa eu fazer uma alteração aqui no meu deployment, eu vou vir aqui e vou alterar o meu CPU pra, deixa eu ver, quanto que eu botei aqui de máximo, botei 800, deixa eu colocar aqui 900, deixa eu só conferir aqui é o máximo 800 agora eu vou aplicar o bctl e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e o time também colocar aqui igual o problema e agora eu vou deus aí já

**[11:50]** deleitei o aplicar o setelha prime f range deployment, tá lá, create pubctl, get deployment, olha lá, eu tenho aqui, ready tá 1, 0, Vamos dar uma olhada no meu réplica 7. Ah lá, eu tenho 1 desired. Current eu tenho 0 e read eu tenho 0. Vamos dar uma olhada no que está acontecendo aqui no meu réplica 7. Ctl, get réplica 7.

**[12:43]** Get não, describe. Describe. Describe. Aqui, ó. Ele está dando o erro de criação. Por quê? O máximo de CPU que eu posso utilizar é 800. E o limite está como 900. Então, eu não posso utilizar esse cara vendo então esse processo de admissão me ajuda a proteger o meu cluster kubernetes limitando os recursos de cada pod é claro que você vai utilizar isso para cada namespace você pode marcar aqui com selectors isso você vai fazer conforme a sua política aí do seu cluster das suas aplicações

---

← [Resources na nossa Aplicação](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a04-resources-na-nossa-aplicacao.md) · [Resource Quota](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a06-resource-quota.md) →
