---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Metrics e escala"
aula: 1
titulo: "Instalar o service metrics no K8S"
duracao: "04:49"
status: transcrita
conteudo_id: 17819
video_id: "7f294379-4d90-48c4-83b0-1c2a73977af0"
temas: []
---

# Instalar o service metrics no K8S

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Metrics e escala](f423-m04-metrics-e-escala.md)

← [Definir resources (request and limits) de CPU e Memória](../m03-pratica/f423-m03-a07-definir-resources-request-and-limits-de-cpu-e.md) · [Criando HPA](../m04-metrics-e-escala/f423-m04-a02-criando-hpa.md) →

## Transcrição

**[00:00]** Hoje o nosso Service Metric do Kubernetes não está instalado aqui no nosso cluster. Então o que eu preciso fazer? Preciso instalar ele. Então se eu roda aqui, por exemplo, kubectl top pods, eu não consigo ver o total de CPU de memória utilizado. Se eu vejo aqui o nodes, também não consigo. Então veja que o nosso Metrics API não está available, não está disponível. Então para isso, você vai acessar este caderno aqui, Kubernetes, Signs, Metrics Server. A gente vai pegar a versão aqui, a última versão. a versão latest para fazer essa instalação, então por exemplo eu posso vir aqui em nossas tags, nas tags, posso vir nos releases mesmo e aqui a gente tem todos os nossos releases, então eu posso vir aqui e eu vou pegar esse component, posso copiar o path dele aqui, vou pegar essa última na verdade, sempre importante a gente ir na versão latest, essa aqui é estável, a latest é essa aqui, então com bastante atenção a gente pega a latest, tem esse carinha aqui, se eu clicar nele aqui vai tentar fazer o download, Mas o que eu preciso, posso copiar aqui o path dele, copiar o caminho.

**[01:11]** Como eu já copiei, eu vou simplesmente aplicar aqui. Então, vou botar um cups .tl, apply, "-f", nesse arquivo. Comando inteiro. Agora basta simplesmente aguardar. E já está ok, se eu tento aqui de novo, ainda não deu certo, mas é uma questão do kind, porque aí no kind eu preciso fazer uma atualização. Quer rodar esse comando aqui? Aí no kind, eu venho aqui, lembrando que esse é específico do kind. Agora aqui já não tem nada a ver com o... Tem que vir aqui, cadê o TLS? Porque se você estivesse no cluster, ele já estaria mais do que o suficiente. Ele já estava ótimo. Deixa eu achar aqui.

**[02:02]** Eu tenho que usar o kubelet em security TLS. Que eu consigo acessar essa informação. Achar aqui. A gente está aqui para baixo. Está aqui, eu tenho que achar esse args. Então aqui eu vou colocar... e que a gente está utilizando aqui o editor e aqui eu vou digitar então vou passar mais um config que é justamente a kubelet então veja aqui ó kubelet mais ou menos kubelet insecure tls esq dois pontos w para salvar e q para sair kit pronto editou Agora, se eu tento aqui de novo, antes disso, eu posso vir aqui, ó, kubectl get pods.

**[03:15]** Vou pegar aqui, ó, menos N, não me preocupo com isso, só para pegar do Namespace diferente. E vou pegar do kubesystem, que é os internos, kubesystem. Então, está aqui do kubesystem. E aqui a gente vai ver que o nosso metric server, o nosso metric server está subindo aqui, ó. Tem que aguardar ele ficar pronto. Quando ele estiver pronto, eu Vou conseguir pegar essas métricas. Olha, já está ficando pronto um, Vou terminar no outro, ou seja, já atualizou eles. Então agora se eu der um CUPS ATL, top pods, Olha só que eu já consigo ver as informações. Então eu consigo ver que o meu pod está utilizando essa quantidade de CPU e essa quantidade de memória. Então veja que a quantidade aqui está bem controlada. E eu consigo não ver só do pod, eu consigo ver também dos meus nodes. Então veja os meus nodes aqui, a utilização, o total utilizado.

**[04:02]** Então aqui é o total de CPU utilizado. Então veja que está bem, ou seja, a gente tem bastante recurso computacional sobrando aqui. Bem otimizada. Obviamente que ela não tem tráfego chegando nela, mas perceba que nossos recursos estão bem otimizados aqui. Beleza? Mas resumindo aqui, o que a gente precisa fazer mesmo é instalar este carinha. Esse Metric Service aqui. Essa alteração que a gente fez aqui é específica do kind. Só no kind que a gente tem que se preocupar com isso. Porque no geral, você aplicou isso aqui, seu Metric Service já está disponível no teu cluster. E você já consegue ter essas informações que são bem úteis. Para a gente conseguir ver como está a utilização tanto de CPU quanto de memória. Tanto dos nossos pods quanto dos nodes, etc.

---

← [Definir resources (request and limits) de CPU e Memória](../m03-pratica/f423-m03-a07-definir-resources-request-and-limits-de-cpu-e.md) · [Criando HPA](../m04-metrics-e-escala/f423-m04-a02-criando-hpa.md) →
