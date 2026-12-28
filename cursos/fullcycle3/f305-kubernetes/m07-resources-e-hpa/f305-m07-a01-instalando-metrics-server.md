---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Resources e HPA"
aula: 1
titulo: "Instalando metrics-server"
duracao: "09:49"
status: transcrita
conteudo_id: 6869
video_id: "148ba9e2-70da-4955-b96a-4074068044ee"
temas: []
---

# Instalando metrics-server

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Resources e HPA](f305-m07-resources-e-hpa.md)

← [Trabalhando com startupProbe](../m06-probes/f305-m06-a06-trabalhando-com-startupprobe.md) · [Entendendo utilização de Resources](../m07-resources-e-hpa/f305-m07-a02-entendendo-utilizacao-de-resources.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente está chegando num capítulo extremamente importante e também extremamente interessante aqui do nosso curso de Kubernetes. E por que eu estou dizendo isso? Porque a parada é o seguinte, quando nós estamos trabalhando com Kubernetes, eu falei pra você que a gente tem a possibilidade sempre de escalar, ou seja, aumentar a nossa quantidade de réplicas, aumentar a quantidade de pods, mas a grande sacada é o seguinte, pra que eu vou aumentar essa quantidade? Quanto de consumo de recursos cada pod ele vai consumir? Então essa é uma pergunta que realmente nunca quer calar, todo mundo acaba fazendo. Se você não tinha se feito ainda, tinha feito essa pergunta pra você mesmo ou pra mim, provavelmente uma hora ia cair a sua ficha, você ia pensar, mas quantos pods eu posso criar no final das contas? Quantos pods eu vou trabalhar para a minha aplicação conseguir escalar?

**[01:09]** E se eu tiver vários sistemas dentro do meu cluster, quantos pods eu consigo colocar? E se um sistema tiver muito mais consumo do que o outro sistema, como tudo isso consegue funcionar? E o grande ponto também é o seguinte, quando nós estamos, por exemplo, trabalhando com nuvens, você vai perceber também que a gente tem algo que a gente chama de auto-scaling. O que é um auto-scaling? É aquele cara que ele acaba escalando automaticamente as instâncias que você precisa, de acordo com o consumo de recursos. Mas como eu poderia, por exemplo, trabalhar com auto-scaling no kubernetes, se eu não sei o quanto de recurso a minha aplicação está usando, ou principalmente quais são os thresholds, quais são os limites que a minha aplicação tem que atingir para eu começar a escalar todos esses pontos? E é por causa disso que a gente vai falar tudo, de forma geral, sobre o que você precisa saber, na média, vamos dizer assim, para as suas aplicações no dia a dia.

**[02:21]** Obviamente que o kubernetes é uma caixinha que, quanto mais você cava e vai mexendo, mais coisa tem, mas a minha ideia aqui é passar o que normalmente você vai utilizar no dia a dia. E uma das coisas que a gente vai ter que utilizar no kubernetes é algo chamado de HPA, Horizontal Pod Auto Scaler. Esse cara aqui, no final das contas, ele vai ajudar a gente fazer esse processo de auto-scaling. O grande ponto é que, para fazer todo esse processo, nós temos que ter algo no kubernetes chamado de Matrix Server. O que esse camarada faz no final das contas? Ele começa a coletar as métricas, em tempo real, de quanto recurso cada pod e cada parte do kubernetes está consumindo naquele momento. A grande sacada do Matrix Server é que ele vai conseguindo pegar essa informação. Obviamente que se você quiser salvar essas informações e utilizar essas informações para tomar outras decisões, fazer comparação, você pode. Inclusive, uma ferramenta muito comum para fazer isso é chamada de Prometheus. Como você queira chamar esse cara, ele gera inclusive dashboards em uma aplicação chamada Grafana, que vai te ajudar muito durante todo esse processo. Então, nesse vídeo aqui, o que eu quero fazer com você é instalar o Matrix Server para você ver como a gente pode trabalhar. Porém, nós sempre temos uma pegadinha.

**[04:06]** Normalmente, quando você está trabalhando com kubernetes nas nuvens ou kubernetes gerenciados no GCP, o GKE, o EKS na Amazon, o AKS no Azure, por exemplo, normalmente esse Matrix Server já vem instalado por padrão. Quando você trabalha no Kind, ele não vem. Então, nesse nosso caso, a gente vai ter que instalar esse Matrix Server. Além disso, normalmente, por padrão, o Matrix Server exige uma conexão segura entre todos os nossos clusters. Então, ele exige para a gente trabalhar com TLS. Mas, o grande ponto é que a gente não tem todas essas configurações feitas por padrão. Então, o que acontece? Eu vou te mostrar como que você faz para instalar o Matrix Server agora aqui no Kind e dar um bypass nessa sacanagem aí para fazer o Matrix Server funcionar. Acredite galera, eu já perdi muito tempo com isso. Eu vou mostrar pra você aonde que eu achei essa possível solução.

**[05:13]** Obviamente que tudo que a gente está fazendo no Kind é para rodar em ambiente de desenvolvimento. Então, dá pra gente fazer uma brincadeira. Então, vamos lá pessoal. A primeira coisa aqui é o seguinte, se você acessar esse cara aqui, esse é o repositório do Matrix Server, o kubernetes-sig-metrix-server. E aqui, basicamente, ele mostra os use cases, ele fala aqui para a gente poder trabalhar com horizontal pod autoscaler ou até mesmo com vertical pod autoscaler que ele adiciona novos nodes, principalmente quando você está trabalhando nas nuvens. E o que acontece? Olha que muito louco, esse cara é escalável até 5 mil nodes no cluster do kubernetes. É coisa pra caramba.

**[06:02]** Agora, o que acontece? Como que você faz a instalação? Você dá um kubectl apply nesse cara aqui, nesse components.yaml. Porém, se você fizer isso no Kind agora, você vai ver que o Matrix Server não vai funcionar direito. Então, eu preciso fazer uma modificação no deployment desse cara para ele funcionar no Kind por conta de TLS e etc. Então, o que eu vou fazer? Eu vou copiar esse cara aqui, vou chegar aqui e vou dar um... deixa eu ver o que eu faço, qual que é a melhor forma. Ah, já sei, eu vou entrar na pasta k8s e eu vou dar um wget e vou baixar esse component aqui pra gente. Então, você vai ver que eu tenho um components.yaml. Eu vou, inclusive, renomear esse cara aqui pra Matrix Server, somente pra gente não confundir esse cara em nenhum momento.

**[07:01]** No Matrix Server, você vai ver aqui que eu tenho service account, a gente vai falar disso. E a gente vai falar aqui, inclusive, vamos procurar o deployment, vamos lá, aqui é o service desse cara, aqui é o API service, deixa eu colocar aqui deployment. Aqui no deployment, no camarada, se você perceber, ele passa alguns argumentos na hora de criar o container aqui. Spec, containers, eu posso passar argumentos ali pra gente. Um dos argumentos que você vai ter que passar, aí nesse caso, é esse cara aqui. Se você for aqui nessa isha aqui do GitHub, eu descobri que é esse cara aqui, a kubelet-insecure-tls. Basicamente, é esse cara aqui que a gente acaba trabalhando. Então, o que eu vou fazer? Eu vou colocar esse cara aqui, e quando eu rodar esse cara, ele vai permitir a gente trabalhar de modo inseguro, sem trabalhar com TLS e etc, pra gente conseguir usar. O que eu faço agora? Eu vou dar um kubectl apply-f e depois eu vou dar um metric-server, eu vou dar um metric-server aqui, ele vai rodar esse cara, eu já tinha rodado algumas coisas aqui nele, e agora o que eu vou fazer é o seguinte, como eu sei que esse metric-server está funcionando no final das contas? Essa que é a grande sacada. Acontece o

**[08:44]** seguinte, o kubernetes tem algo chamado de kubectl api-services. Opa, get-api-services. Esse cara aqui, no api-services, ele vai mostrar todos os serviços que a gente tem disponível ali na API. E se você olhar aqui, eu tenho um camarada agora chamado de kube-system aqui, metric-server, e esse cara aqui é o cara que você vai olhar para ver se está tudo ok. Se você olhar a available-to-be-true, é que deu tudo certo a sua instalação do metric-server. Você fazendo isso, a gente está pronto para ir para o nosso próximo passo para conseguir trabalhar com a nossa aplicação, gerenciar recursos, fazer escalamento, escalonamento automático.

**[09:42]** Então, a gente vê no próximo vídeo.

---

← [Trabalhando com startupProbe](../m06-probes/f305-m06-a06-trabalhando-com-startupprobe.md) · [Entendendo utilização de Resources](../m07-resources-e-hpa/f305-m07-a02-entendendo-utilizacao-de-resources.md) →
