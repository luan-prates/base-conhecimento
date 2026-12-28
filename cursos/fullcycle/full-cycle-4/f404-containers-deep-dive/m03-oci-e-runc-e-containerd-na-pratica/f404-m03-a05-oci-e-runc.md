---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 5
titulo: "OCI e runc"
duracao: "07:55"
status: transcrita
conteudo_id: 14579
video_id: "7d5f4d90-07bf-4595-9b51-a40f9b1ad999"
temas: []
---

# OCI e runc

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [Containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a04-containerd.md) · [Containerd e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a06-containerd-e-runc.md) →

## Transcrição

**[00:00]** Bom, pessoal, então vamos falar aí sobre Docker, OCI e CNCF. O que esses três caras têm a ver, né? Porque a gente tem o projeto Docker, que foi criado inicialmente pela Docker Inc. A gente tem a OCI, que é a iniciativa de Open Containers, e a gente tem a CNCF. Qual que é a relação de tudo isso, tá? Então, o que acontece? O Docker era um sistema monolítico. Nesse sistema monolítico, ele tinha alguns componentes para a gente ter execução de containers, tá? O Docker, quando ele começou a ser modularizado e deixou de ser um monolito, ele pegou, tá? Baseado em todo o código que ele tinha pra criar containers e ele criou, tá? Baseado em todo o código que ele tinha pra criar containers e ele criou uma ferramenta chamada de RunC, tá?

**[00:50]** O que que é a RunC? Basicamente é o que faz a execução de um container. Ele pegou essa ferramenta, esse componente chamado RunC e fez a doação desse cara. Então o RunC é uma ferramenta que serve como runtime para containers, permitindo a criação e execução de containers de acordo com as especificações da OCI. Então se você perceber, na hora que o Run-C foi criado ali, o que aconteceu? Ele já seguiu as especificações do OCI. Então ele fez essa doação. E se você perceber, o Run-C se tornou a implementação de referência da especificação do runtime da OCI, desempenhando um papel ali muito importante para padronizar essa interoperabilidade.

**[01:42]** Então o que acontece é o seguinte, a OCI falou, poxa, a gente tem essas especificações, por onde a gente começa? A gente vai criar do zero? Então, houve a doação do RunC para CNCF, que é Cloud Native Computing Foundation, e o OCI, o RunC hoje, ele é open source. Então, ele tem um repositório, que se você quiser olhar, que é o OpenContainers barra RunC, e hoje ele roda independente da Docker. Apesar de ter melhorias, Docker Inc. e outras empresas contribuem ali para melhorar cada vez mais a execução ali do RunC. Então, se a gente for falar mais em baixo nível nos dias de hoje, em relação para a criação e execução dos containers, pela especificação da OCI, o cara é o Run-C.

**[02:42]** Esse projeto é o projeto que, no final do dia, roda para subir os nossos containers e tem toda uma padronização por trás, tá? E o que que acontece? Quando esse Run-C foi criado houve, né, essa doação e na parte de Docker Distribution, o que que a Docker fez na realidade e na doação? Ela fez o seguinte, ela doou o Container Registry, tá? Pra Cloud Native Computing Foundation, tá? Eu não tenho certeza nesse momento se o RunC, tá? Depois eu posso confirmar pra vocês, também hoje tá sendo um projeto da CNCF ou um projeto da OCI. Pelo que eu saiba, o OCI ele faz parte do Open Containers, tanto que o próprio repositório está baseado no Open Containers.

**[03:34]** Mas uma coisa é fato, o Docker tem o Docker Hub. O Docker Hub é um Docker Registry. E para a CNCF não partir do zero para criar container registries, etc., ele pegou um outro padrão, tá? E o que que ele fez? Esse software do container registry, hoje em dia, ele se chama Distribution, baseado no padrão que a gente tem de especificação do Distribution, e ele fornece uma implementação de registry para armazenamento e distribuição de imagens, seguindo as especificações da distribuição do OCI. Tá ali, inclusive, o blog post do anúncio que a Docker fez, tá?

**[04:21]** Para doar esse Docker Distribution para a CNCF. O que acontece, galera? Naquele momento, basicamente, o Container Registry padrão que seguia o CI era o Docker Registry, e que hoje chama Distribution. Ele doou isso e isso possibilitou ser utilizado como benchmarks, como código de base, etc., para que outros registries, além do registry que o Docker já tinha, eles pudessem ser criados utilizando os mesmos padrões. Eu acho que muita gente, nesses momentos, acabam pensando o seguinte, cara, a Docker tinha tanta tecnologia, como que eles saíram doando tudo, tá?

**[05:10]** Doando tudo, né? Anos de trabalho, pesquisa em desenvolvimento, contratando desenvolvedores. Mas, caras, o que dá para perceber aqui claramente, que é uma das características fortes da Docker, é que ela sabia que somente ela jamais conseguiria mudar o mercado completamente para a área de containers. Provavelmente, se não tivesse a OCI, a gente teria containers no formato da Amazon, containers no formato do GCP, containers, sei lá, na Digital Ocean, containers privados, né? Ia virar simplesmente uma bagunça. Mas o que a gente pode perceber é o seguinte, conforme a Docker faz isso, ela obviamente vai beneficiar outros players, mas ao mesmo tempo, o ecossistema do mundo dos containers iria crescer absurdamente e ia também impulsionar o seu próprio projeto.

**[06:06]** Sabe aquela parada que apenas uma andorinha não faz verão? O Docker foi a primeira andorinha, de forma geral, a conseguir sair voando com todas as ferramentas de uma vez. Sendo que a gente tinha o LXC, mas não dá para comparar o Docker com o LXC em relação de efetividade, facilidade de uso, ferramentas, tudo numa coisa só. Então, por conta disso, o Docker pensou, existe somente eu, eu não sei se isso vai ser espalhado para todo mundo. A Docker Inc. criou projetos do Docker Enterprise e coisas desse tipo, tentando atender clientes grandes e tudo mais. Mas, no final das contas, a gente teve essa padronização. Com toda essa padronização a CNCF também pôde tocar o projeto do Kubernetes pra parte de containers.

**[06:55]** A Docker naquele momento ela deve ter sofrido isso aqui é achismo, tá? Mas porque a Docker tinha um projeto, e tem ainda mas eu não conheço mais ninguém que usa, que chama Docker Swarm, que é um concorrente do Kubernetes, mas não chega nem perto do que é o Kubernetes hoje. Ele simplesmente, o Docker Swarm, que era uma forma de orquestrar múltiplos containers, rodar de forma distribuída e tudo mais, ele foi engolido pelo Kubernetes, que se tornou o novo, como muita gente chama, o novo sistema operacional da nuvem, tá? Então, é isso, tá? Que eu queria falar nesse slide, e obviamente, tá? A gente vai começar a se aprofundar nesses runtimes, e depois você vai entender o que é um run time mais de baixo nível e run times um pouco mais de alto nível.

**[07:52]** Então, vamos lá para o nosso próximo passo.

---

← [Containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a04-containerd.md) · [Containerd e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a06-containerd-e-runc.md) →
