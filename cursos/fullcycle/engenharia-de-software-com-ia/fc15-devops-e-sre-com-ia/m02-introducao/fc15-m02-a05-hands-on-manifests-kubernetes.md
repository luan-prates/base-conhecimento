---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Introdução"
aula: 5
titulo: "Hands-on: Manifests Kubernetes"
duracao: "12:16"
status: transcrita
conteudo_id: 18503
video_id: "387b541e-cb4e-4179-9c33-72683e3157fe"
temas: []
---

# Hands-on: Manifests Kubernetes

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Introdução](fc15-m02-introducao.md)

← [Hands-on: Docker Compose e Manifests Kubernetes](../m02-introducao/fc15-m02-a04-hands-on-docker-compose-e-manifests-kubernetes.md) · [Hands-on Runbook Operacional](../m02-introducao/fc15-m02-a06-hands-on-runbook-operacional.md) →

## Transcrição

**[00:00]** Ó, acabei de criar mais uma parte aqui, que é a parte do StatefulSet do Postgres, ele já estava criando, então demorou um pouquinho para criar por causa da questão que é muito grande, né? O StatefulSet do Redis, ele já está aqui com o Redis criando, e o Service para o Redis. Então ele cria o Service e aqui em cima ele cria o Postgres, né? E logo abaixo aqui o Service para o Postgres. Aqui o Redis e logo abaixo aqui o Service do Redis. As aplicações vão se conectar no Service aqui. O Deployment, que aqui é a nossa aplicação em si que está sendo executada. O Service da aplicação expondo a porta 8000, que é a porta padrão da nossa aplicação. O HPA, que é a parte de escala. Se vocês notarem aqui, ele vai pegar a CPU utilization se for acima de 70%.

**[00:59]** Ele vai fazer a escala e aqui serve a mesma coisa para o pod, se a CPU, a média de CPU estiver acima de 350 MB, ele vai fazer a parte também, CPU, a verdade, a CPU vela é acima de 350 MB, ele vai fazer também a escala do pod ali. Aqui a gente tem a parte de Network Policy e finalmente ele criou todos os arquivos lá, um total de nove arquivos. Primeiro é o Namespace, ConfigMap com as variáveis não sensíveis, os Secrets com as variáveis sensíveis em base64, PostgreSQL e um StatefulSet aqui e o PostgreSQL StatefulSet também. Agora, com todos os arquivos criados, a gente pode aplicar isso no nosso K3D e ver a aplicação rodando em um cluster Kubernetes. Ok, pessoal? Arquivos gerados, vamos continuar aqui para fazer a validação desses arquivos, beleza?

**[02:06]** Primeira etapa, vamos dar um clear aqui e vamos começar a aplicar os nossos serviços, ok? A gente tem uma ordenzinha aqui de aplicação, o primeiro vai ser, a gente já fez o build da imagem, né? Antes da gente, normalmente as imagens elas são... Explicar antes como é que funcionam essas imagens. Normalmente elas são publicadas na internet, ou publicadas em um repositório específico da internet, ou em um servidor SR, seu, onde você tem toda a parte ali de guardar imagens dos seus serviços, etc. Então, ele já busca essas imagens de um serviço específico. Porém, essa imagem nossa não está publicada, ela está localmente no nosso serviço. Ok?

**[02:54]** Então, basicamente, o que a gente vai fazer na primeira etapa aqui? A gente já fez o build da imagem, a imagem está disponível no Docker. Lá no K3D, a gente tem um comandinho que vai chamar K3D image import, import, aí a gente vai falar aqui qual que é a imagem, app-api2.laytest, ok, "-c mycluster". Então aqui basicamente estou importando a imagem de dentro do Docker para o meu cluster. Então vamos dar um enter aqui para a gente fazer a importação da imagem. Estou pegando a imagem que está deployada hoje, que fez o build e está dentro do meu Docker e coloquei para dentro do meu cluster K3D do Kubernetes.

**[03:50]** Feito isso, nós vamos aqui criar a primeira parte. Vamos dar um comando aqui antes, que é o kubectlns. Opa, getns, se eu tiver errado. A gente tem aqui alguns namespaces que a gente tem disponível lá dentro do nosso Kubernetes. Então, o nosso namespace, vocês notaram que eu já falei um pouco antes, o nosso namespace se chama epitemo -mba. Então, a gente precisa criar esse namespace. O que é um namespace? É um isolamento a nível de serviço, a nível de software, dos contextos dentro do Kubernetes. Então, um namespace é como se fosse um ambientinho separado dentro do Kubernetes, que lá você pode criar diversas coisas que forem necessárias para dentro daquele ambiente que você vai usar.

**[04:51]** Então, na primeira parte, a gente vai dar um kubectl. apply, "-f", que é menos arquivo, né, fdefile, k8s, barra, namespace, dá um tabzinho que ele completa para você, namespace .yaml. Então, ele simplesmente dá a mensagem para você, namespace, demo app MBA criado. Ok? Então agora a gente vai dar de novo aquele outro comando, kubectl get ns. Agora a gente tem aqui um demo app MBA. com 11 segundos de criação. Foi criado há 11 segundos atrás, que é assim que eu fiz o comando lá. Legal? Então agora a gente vai fazer um outro comando. Vou dar uma limpada na tela aqui, vou só copiar o nome do nosso namespace, dar uma limpada na tela e vou dar um kubectl get pods menos n de namespace e colocar no nosso namespace.

**[05:52]** A gente não consegue ver Nenhum pod aqui dentro, porque a gente não tem nada lá dentro. Nenhum pod ainda disponível lá, ok? Na próxima etapa, a gente vai criar um config map. Então, vou copiar o comando aqui, vai ser mais fácil, não vou digitar tudo de novo, mas eu falo com vocês qual que é o comando. Vou dar um kubectl apply –f k8s configmap .yml. Criou o config map lá dentro do meu namespace. Feito isso, vamos para o próximo aqui. Na verdade, vamos dar uma conferida se ele está lá. kubectl get config map menos n colo name do namespace.

**[06:45]** Deixa eu pegar o nome do namespace, que eu já perdi ele aqui. Demo app MBA. Feito isso, a gente tem aqui API config map. e aqui dentro o que eu precisava de configmap criado há 31 segundos atrás. Detalhe, se vocês notarem, quando eu dou apply aqui, eu não estou passando o namespace aqui, mas dentro do arquivinho, vamos pegar aqui o configmap como exemplo, A gente tem aqui o namespace definido, demo app BA, Por isso que ele consegue ir para o namespace correto. Então está tudo definido aqui dentro do nosso manifesto Kubernetes. Ok? Bora para o próximo.

**[07:32]** Já temos o ConfigMap. Vamos aplicar o Secrets aqui. Ok? Criado o Secrets. Agora a gente vai fazer a criação do pod do Postgres. Criei. O pod do Postgres tem dois manifestos lá dentro. Tanto do Postgres quanto dos services do Postgres. O pod do Redis criado. Nossa aplicação depende do Postgres e do Redis para funcionar. Então a gente vai fazer uma validação para ver se esses dois carinhas subiram. Então aqui tem um comando que chama kubectl wait for condition ready pod postgres -n timeout 120 segundos.

**[08:21]** Então eu vou validar se o Postgres está criado. Então parece que o Postgres está ok. Vamos dar um get pod para a gente verificar. Então, kubectl get pod, menos n, o nome do namespace. Vamos pegar aqui de novo o nome do namespace, demo app BA. Nós temos dois pods, postgres e heads, criados lá dentro com status de running. Eles já estão prontos para funcionar. Ok? Então agora nós vamos dar um comandinho aqui para fazer o deploy da aplicação. Agora que é a hora.

**[09:06]** A gente vai fazer a subida da aplicação lá dentro do nosso ambiente Kubernetes. Ok? Deu um erro aqui. Deploying enable. Disable. Decoding erro. Failed. Expecting plate. Read on the root file. Error set. Pass request. Ah, esse aqui é bem tranquilo. Então, a gente abriu aqui o deployment. A gente consegue ver que esse read-only root file aqui não foi reconhecido. File system. Mas aqui a gente pode pensar também, se vocês se depararem com um erro, a gente vai copiar esse erro aqui. Copiar toda a linha de comando, voltar aqui no nosso editor de código e mostrar para ele qual é o erro que aconteceu.

**[09:57]** E pedir AI para resolver. Então a gente consegue usar AI também para isso. Ok? Então vamos ver o que ele vai dar de resultado aqui. Está lendo no arquivo. Está fazendo o processamento. Então ele simplesmente trocou aqui. Ele trocou esse region file set para true. Ele tirou já dentro do context level. E fez a aplicação aqui. E está mandando a gente aplicar novamente. Vamos testar agora para ver se vai funcionar. Copiado o comando. Vamos comandar de novo. E acabou de criar a nossa aplicação. Temos ela. Então a gente consegue ver o poder da AI também para a gente conseguir resolver alguns problemas. Até o pessoal de SRE usa bastante para fazer isso. Legal?

**[10:43]** Então, feito isso, a gente agora vai criar as três últimas partes aqui, que é o serviço que aponta para os nossos pods. Criado o serviço. E a gente pode aqui criar o HPA para fazer o autoscale do nosso pod, criar o HPA e a Network Policy para a gente saber o que tudo que entra, o que pode sair, o que pode entrar de fora para o nosso serviço. Todos os nossos serviços estão criados, todos os nossos manifestos de Kubernetes estão criados. Vamos dar um clear aqui e vamos fazer alguns comandinhos aqui de kubectl -get. pod -n, vamos pegar de novo aqui, que deve ter mais espaço, demo -app -mba -n, para a gente pegar o namespace, e aqui a gente tem todos os pods criados, todos com status de running.

**[11:41]** Então, a gente pode agora fazer um teste da nossa aplicação. Como a nossa aplicação não está rodando no local, ela está dentro de um cluster Kubernetes, a gente precisa fazer um esquema que se chama port-forward. O que é esse port-forward? A gente consegue se conectar com o Kubernetes na nossa máquina e o Kubernetes entrega uma porta do serviço dele para a gente na nossa porta local. A gente faz essa conexão e a porta do serviço fica exposta localmente para a gente. Assim que a gente vai conseguir fazer a chamada do serviço usando o localhost.

---

← [Hands-on: Docker Compose e Manifests Kubernetes](../m02-introducao/fc15-m02-a04-hands-on-docker-compose-e-manifests-kubernetes.md) · [Hands-on Runbook Operacional](../m02-introducao/fc15-m02-a06-hands-on-runbook-operacional.md) →
