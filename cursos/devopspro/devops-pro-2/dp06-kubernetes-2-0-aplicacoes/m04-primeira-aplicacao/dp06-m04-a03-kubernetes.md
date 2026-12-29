---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeira aplicação"
aula: 3
titulo: "Kubernetes"
duracao: "12:05"
status: transcrita
conteudo_id: 658
video_id: "be29726f-3c7e-4bd0-9dc7-c09bee8d769a"
temas: []
---

# Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeira aplicação](dp06-m04-primeira-aplicacao.md)

← [Imagem Docker](../m04-primeira-aplicacao/dp06-m04-a02-imagem-docker.md) · [Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a01-introducao.md) →

## Transcrição

**[00:00]** Então agora vamos começar a criar aqui o deploy dentro do Kubernetes. O primeiro passo é a gente criar aqui o nosso arquivo de manifesto. Então eu vou abrir aqui o VS Code e eu vou colocar, eu vou fazer o seguinte, eu gosto, quando eu vou colocar tudo no mesmo repositório, eu gosto de colocar aqui um diretório K8S, onde eu coloco tudo que é referente ao Kubernetes naquele projeto. Ah, Fabrício, mas eu já vi cenários onde o arquivo IEMO fica num outro repositório, diferente do projeto. Sim, você pode fazer isso também. Aqui não é o foco em relação a isso. O foco é criar o deploy no kubernetes então vou colocar tudo junto que é importante principalmente para você que tá estudando tá dando seus primeiros passos que tudo num local só para você documentar o seu estudo então aqui eu vou colocar diretório k8s e eu vou criar o arquivo deployment.emo certo e agora a gente vai criar o manifesto primeira coisa que eu eu vou colocar vai ser criar o meu deployment e eu vou declarar aqui o API version, certo?

**[01:13]** E aqui, no caso do deployment, ele é o apps barra v1. Novamente, se você quiser ver qual é o API version do objeto, é só você executar o kubectl api resources, certo? E você vai conseguir visualizar aqui, no caso, cadê o deployment? Deixa eu achar ele aqui. Cadê, cadê, cadê? Tá aqui, ó, deployment apps v1, certo? Eu posso diminuir aqui um pouquinho, pra ficar melhor de visualizar, beleza? E no caso caso tá aqui o depoimento é é psv 1 e no caso o caid vai ser depoimento então eu já vem aqui coloco o kind o pa o kind aqui como depoimento certo ele vai me dar e o autocomplete que estou utilizando aqui a extão do VSCode, mas eu não vou colocar aqui o autocomplete.

**[02:07]** Vamos agora colocar aqui o metadata, botar aqui o name, e aí eu vou botar aqui conversão temperatura, certo? Dessa forma. E aqui eu coloco o meu spec, certo? Vou colocar a especificação do meu deployment. A primeira coisa que eu vou colocar aqui no meu manifesto, na especificação do meu deployment, é a quantidade de réplicas que eu quero rodar. Então, eu já coloco aqui réplicas, deixa eu botar aqui, vou botar 5 réplicas, vai? Então, coloco aqui 5 réplicas, você pode colocar 1, 2, não tem problema nenhum. Vou colocar aqui 5. E também vou colocar o selector, para marcar aqui qual vai ser os pods que eu vou gerenciar.

**[02:54]** No caso aqui, vou utilizar o match labels. E aí eu coloco aqui o app conversão temperatura também. Vou colocar dessa forma lembrando que aqui eu tenho que bater essa lei bolar com um pode senão não vai achar e o pode que ele vai ter os podes que ele vai gerenciar certo depois disso eu coloco aqui o meu template que vai ser o template do pode que vai ser gerenciado aqui no meu deployment. E aí, o que eu vou colocar? Vou botar aqui primeiro o metadata. Aqui eu não vou colocar o nome, porque o nome vai ser criado dinamicamente. Vou colocar aqui só a label, que tem que bater aqui com o selector que eu acabei de criar. Então, eu já vou copiar e colar aqui, simples assim.

**[03:43]** Então eu já vou copiar e colar aqui, simples assim. E agora eu coloco o spec, para colocar a especificação aqui do meu pod. E aí, o que vai estar na especificação do pod? Os meus containers. No caso aqui, só vai ter um container. Então eu já coloco aqui a declaração dos containers. Eu vou colocar aqui o nome desse container como conversão. Como eu disse, só vai ter um a imagem, eu vou definir aqui vai ser a imagem que eu acabei de subir lá para o meu Docker Hub então eu vou colocar aqui kubectl kubedev.io barra conversão temperatura vou colocar aqui a minha tag tag.io barra conversão temperatura, certo? Vou colocar aqui a minha tag. Lembrando, sempre é uma boa prática você definir a tag que você vai utilizar.

**[04:34]** Isso é uma boa prática lá no Docker e também não vai deixar de ser uma boa prática aqui. Declara aqui a tag que você vai utilizar. E eu botei aqui imagem, caso aqui é image certo e aqui na declarei a imagem agora eu vou declarar aqui as portas que eu vou utilizar aqui desse container mapeada no meu pódio no caso aqui eu vou utilizar a porta 8080 que inclusive aqui está aqui no expose, no dockerfile. Vou colocar aqui o name. Deixa eu colocar o name aqui na frente. De vez em quando, algumas manias que eu tenho. Eu gosto de colocar o name aqui na frente. Então, http, certo? Aqui o container port vai ser 8080.

**[05:20]** E o protocolo vai ser tcp, certo? É tão simples quanto isso então aqui na dessa forma a gente criou o manifesto de deployment da aplicação como eu disse antes é aqui vai estar aparecendo esse o warning aqui esse amarelo aqui mas é porque eu não especifiquei aqui a quantidade de recursos que esse cara vai utilizar A gente ainda não falou sobre isso Então por enquanto eu vou colocar dessa forma Não tem um problema aqui da aplicação não rodar e tal Os problemas vão ser outros que a gente vai ver depois Mas vai funcionar aqui de boa Então aqui eu criei o deployment Eu poderia já até rodar Vou até fazer o seguinte vamos rodar esse cara aqui para ver se vai funcionar antes de ir para o service vamos ver aqui vou dar um clear beleza agora eu executo kubectl apply menos f k8s deploy e aplico já lá e já criou o bictr e é tipo pode para gente ver ele já começou aqui a criar os meus pode eu posso vir aqui com bictr get deploy ele vai estar aqui mostrando também o deploy aí a gente é porque esse ano criadas posso ver que também kubectl get réplica set para verificar aqui também ou posso usar kubectl get all para ver tudo, está aqui fazendo a criação de tudo está criando aqui os containers deve estar pegando lá imagem e tal esse processo demora um

**[07:03]** pouquinho dependendo do tamanho da imagem. Por isso que é importante fazer imagens sempre otimizadas e com o mínimo necessário. Ter aqui o meu deployment e aqui o replica set. Certo? Então, deixa eu conferir aqui de novo. CubeCTR GetPod só para ver se está tudo rodando. Ainda não está rodando. O processo aqui está demorando. Bom, mas enfim, não tem problema. Enquanto ele está aqui criando, vamos criar aqui o nosso service. Certo? Então, eu vou vir aqui, vou separar com os três traços e eu vou fazer aqui a mesma estrutura. API version, no caso aqui vai ser v1, certo? Vou botar aqui o meu kind sendo, no caso aqui, o service, certo?

**[07:53]** Aqui no caso ele tem o autocomplete, mas eu não vou usar. Vou botar aqui o metadata e aí eu coloco o name dele como conversão temperatura também. E aí aqui eu vou botar a especificação com o spec e agora o que que eu vou fazer vou utilizar aqui o selector para selecionar quais os podes que eu vou expor no caso aqui eu vou colocar o mesmo aqui de cima na app conversão temperatura, certo? Dessa forma aqui, beleza? E agora eu vou declarar aqui o tipo do meu service como node port, já que a gente está rodando aqui local com K3D. E agora também vou declarar aqui as portas que eu vou expor.

**[08:42]** Então, vou botar aqui o mesmo esquema o porta eu vou botar a porta 80 o target porte eu vou botar 80 caso vamos subir aqui na botar aqui bonitinho certo assim certo é o protocolo vai ser tcp aqui eu tô botando todos os campos mas o name não precisaria colocar o protocolo também não né porque ele vai utilizar o default mas eu quero colocar aqui tudo certinho. E no caso eu vou colocar também o NodePort aqui, eu vou especificar a porta que vai ser utilizada no NodePort, porque a gente fez lá o port bind do nosso container aqui para a nossa máquina local para poder acessar o service.

**[09:43]** Então agora, criei também aqui o service. Eu posso vir aqui e executar o kubectl apply-f k8s, que é o diretório deployment. Aplico. Ele vai aqui adicionar o service. Aqui não vai alterar nada, porque eu não terei nada lá no meu depoimento então agora tudo ctr gatchol aqui ó consigo ver é todas as minhas aplicações aqui os meus pode já estão rodando aqui ó eu tenho o meu serviço já criado então agora se eu atualizar aqui o local rosto e 30 mil a eu tenho a minha aplicação com versão temperatura rodando.

**[10:28]** Então aqui, se eu for atualizando aqui, ele vai fazer depois o balanceamento de carga. Aqui, conforme eu vou atualizando, se eu pegar aqui, por exemplo, ele vai balanceando aqui para mim a carga. ele vai balanceando aqui para mim a carga e você consegue fazer aqui o teste da aplicação vou botar aqui vai em rádio para céu se botar aqui 50 converter e já me mostra aqui e eu tenho aqui toda a escalabilidade e resiliência da minha aplicação. Eu consegui rodar tendo o deployment para gerenciar o replica 7. Aqui eu tenho o replica 7 criado para essa versão, caso eu altere ele vai fazer aqui atualização e eu tenho aqui os meus pods criados sendo gerenciados pelo replica 7, certo?

**[11:19]** Bom, show de bola! Então a gente conseguiu aqui subir uma aplicação simples utilizando o Kubernetes. Agora eu quero que você exercite e explore aqui essa aplicação. Deleta os pods, vê esse cara funcionando, tendo ali a escalabilidade, a resiliência. Utiliza o rollout history, o rollout undo para verificar as trocas de versão. Explora aí os recursos que você aprendeu do kubernetes importante também pega uma aplicação é simples assim como o conversão de temperatura e faz o depoide dela também pega bota para rodar compartilha lá na comunidade compartilha no seu linkedin me marca mostra a sua evolução e o seu aprendizado

---

← [Imagem Docker](../m04-primeira-aplicacao/dp06-m04-a02-imagem-docker.md) · [Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a01-introducao.md) →
