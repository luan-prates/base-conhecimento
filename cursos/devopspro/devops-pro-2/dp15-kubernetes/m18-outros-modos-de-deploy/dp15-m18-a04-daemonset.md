---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 4
titulo: "DaemonSet"
duracao: "12:13"
status: transcrita
conteudo_id: 135
video_id: "d6e62f93-ed53-4ad2-861b-6404f812e23a"
temas: []
---

# DaemonSet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a03-daemonset.md) · [Job e CronJob](../m18-outros-modos-de-deploy/dp15-m18-a05-job-e-cronjob.md) →

## Transcrição

**[00:00]** Como exemplo de Demon Set, eu vou utilizar aqui um dos componentes do Prometheus. Prometheus é a ferramenta de coleta de métricas que nós vamos ver lá nas aulas bônus. Mas aqui eu vou utilizar com o fim de demonstrar para vocês o Demon Set. Eu vou executar aqui o NodeExporter, que é o componente do Prometheus que coleta os dados de cada nó do cluster Kubernetes. Então, consequentemente, eu tenho que ter um processo dele em cada nó do meu cluster. Então, o cenário ideal para utilizar o Dimonset. Vamos usar ele aqui. Deixa eu criar aqui o arquivo. Prometheus node.yaml E vamos agora criar aqui o dimon 7 api version apps v1 kind da da da da da da da da da da da da da da da da da da da da da da da da da da da selector, colocar aqui match labels app prometheus-node beleza colocar aqui agora o template bem parecido com o deployment

**[02:07]** Vou colocar aqui o labels e aqui eu tenho que colocar igualzinho beleza spec prometheus node export vou colocar aba para cá, tentar melhor, vou colocar aqui a imagem, exporter v1.0.1 args f.procfs fs proc fs opa f igual a barra host barra proc passar aqui o outro argumento f ponto sys fs não se preocupem com essas configurações aqui que vocês vão ver isso tudo lá no nosso bônus sobre prometeu só se preocupe com que vai acontecer com a distribuição com a escalabilidade com comportamento do demon set tá esses detalhes aqui vocês vão ver lá na nossa aula falando sobre prometeu só se preocupem com

**[03:48]** a estrutura do Iemo vocês vão ver que é assim tá vendo que é igualzinho tem os argumentos é bem parecido que realmente muda é o kind mas vamos fazer aqui e ver como é que o que que ele vai fazer como é que ele vai se comportar qual é a diferença entre ele o deployment e o stateful set aí aqui eu vou colocar a porta no caso 9 ser o barra host barra proc aqui eu vou voltar aqui pera aí beleza voltei aqui vamos botar esse volume ok ok, video on botatu, que ele vai ser somente leitura, vou copiar esse cara aqui embaixo que eu vou ter que fazer um outro volume também bem parecido, no caso aqui só vai mudar para cis, aqui também, descer aqui e vou declarar agora os volumes os volumes tem que tá aqui na mesma linha do container no caso já tá eu vou colocar aqui volumes colocar aqui o no caso vai ser o aqui eu vou colocar diretamente o que vai ser vai ser diretamente um hostpath que eu vou utilizar

**[05:29]** eu vou pegar um arquivo não tem muita diferença na verdade não tem diferença nenhuma em relação ao que a gente costuma fazer com deployment até também com statefulset statefulset é o que diferencia mais por conta do do Presidente volume e claim template mas o resto bem parecido vou executar aqui agora kubectl apply f prometer os nodes aplico esse cara beleza vou listar aqui, kubectl get pods e eu tenho aqui, ó, os meus pods rodando no caso, eu estou rodando dois, por quê?

**[06:32]** porque se eu listar aqui, ó, kubectl get nodes eu também tenho dois nós e se eu executar aqui novamente, kubectl get pods output wide e eu vou ver que esse cara aqui ó ele tá um em cada nó tá vendo então ele sempre vai ter um em cada nova vamos fazer um teste agora pegando aqui o Scaleway e aumentando o número de nós pegar aqui deixa eu autenticar vou entrar aqui no kubernetes capture aqui tem criado tenho aqui ó dois nós aqui em cima vou vir aqui e vou vou vir aqui e vou aumentar vou editar aqui e aumentar o número de nós vou botar seis nós nós. Fazer o update, beleza. Vamos ver esse cara aqui, ó, kubectl get nodes, deixa eu aumentar aqui, pronto. Fica mais fácil ver. kubectl get nodes, ainda tá com dois. Deixa eu dar um tempinho aqui para ele criar os nós agora já criou aqui mais duas só que eles estão ainda em criação, CTRL, GET POS, ainda tá com 2, GET NOTES, já tá com mais um, um detalhe muito importante que a gente consegue ver também que não nem space cubi system eu tenho uma porrada de monstros que vem ctl get

**[08:51]** o irmão 17 o m ubi system e aqui ó eu tenho uma porrada de DemonSets. Aqui eu tenho o Sion, tenho o Cubeproxy. O Cubeproxy é um DemonSet, porque ele tem que estar rodando em todos os nós. O Sion, ele é o CNI, então ele também tem que estar em todos os nós. Então, eu tenho vários processos rodando na minha máquina com o DemonSet. Vamos ver se o nosso já subiu. Get nodes. Estão todos prontos. Um get pods aqui. Pegamos até um sendo criado aqui. Alguns já estão rodando e outros já estão. Esses aqui já estão rodando e esse aqui tá sendo criado e eu dou um clear aqui ó no kubectl get pods eu tenho aqui todos funcionando você vê aqui ó kubectl port forward pod porte ford pode 80 80 80 80 80 eu tenho as métricas daquele nó do cluster se eu for pegar aqui

**[10:32]** um outro pode eu vou ter dele também então é assim que funciona o dimon, já está rodando, se eu vier aqui e matar algum nó, deixa eu vir aqui e bater aqui, pegar nesse pool, editar, se eu diminuir esse cara para 2 de novo, ele vai diminuir automaticamente o número de pods. mctl get nodes Olha lá, está entrando em processo de eliminação daqui a pouco vai sumir Ah, eu estou com dois novamente eu tô com dois novamente aqui ainda tá com os seis mas já vai sumir deixa eu dar mais um tempinho que ele já vai sumir tá lá novamente dois pods do meu dimon 7 então é assim que o de mão certo funciona recapitulando é muito recomendado em processos que envolve a infraestrutura do kubernetes no seu dia a dia nas suas aplicações você vai usar muito pouco de mão certo vai usar mais o stateful 7 de mão certo você vai utilizar mais quando você precisar de algo que envolve coletar ou interagir com a infraestrutura do seu cluster.

**[12:07]** Não que não possa usar na sua aplicação, mas não faz tanto sentido.

---

← [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a03-daemonset.md) · [Job e CronJob](../m18-outros-modos-de-deploy/dp15-m18-a05-job-e-cronjob.md) →
