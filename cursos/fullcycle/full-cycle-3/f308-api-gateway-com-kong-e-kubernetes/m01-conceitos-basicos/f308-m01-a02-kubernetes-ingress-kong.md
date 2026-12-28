---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Conceitos Básicos"
aula: 2
titulo: "Kubernetes ingress kong"
duracao: "09:30"
status: transcrita
conteudo_id: 8568
video_id: "a9b08d9c-e0f2-4c22-9ba1-8ab5c1fbde5c"
temas: []
---

# Kubernetes ingress kong

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Conceitos Básicos](f308-m01-conceitos-basicos.md)

← [Principais conceitos](../m01-conceitos-basicos/f308-m01-a01-principais-conceitos.md) · [Modelos deployment kong kubernetes](../m01-conceitos-basicos/f308-m01-a03-modelos-deployment-kong-kubernetes.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente viu um pouquinho, na primeira aula a gente viu um pouco dos principais conceitos, agora a gente vai ver como o Kong funciona no Kubernetes e como que a gente adequa alguns elementos do Kong API Gateway para o Kubernetes. Então, a primeira coisa que a gente precisa entender é o que é um Kubernetes índice. Lembra que o Kong é API Gateway, API Gateway em geral se relaciona à entrada do fluxo de request na sua infraestrutura. E a maneira de fazer isso usando o Kubernetes é através do ingress, o objeto ingress. Na real, o ingress consegue fazer a exposição de rotas HTTPS e HTTPS para fora do cluster, fluxo TCP também.

**[00:48]** E esse roteamento de tráfego, você usa um objeto do Kubernetes chamado ingress que você faz a configuração para o Kubernetes entender. Quando vem naquela rota, por exemplo, ABC, eu quero que vá para o serviço B. Essa figura mostra um pouco melhor de como o Kubernetes ingress funciona. Então, a gente tem aqui o elemento ingress, que é esse o nosso objeto de estudo. A gente está vendo que os clientes chegam no nosso cluster, aqui tem algumas regras de load balance, mas o cliente chega no cluster através do ingress. Uma vez que o ingress tem as regras de roteamento, ele é capaz de entender aquele request e mapear ele para o serviço correto, que é uma abstração de rede de Kubernetes.

**[01:43]** Então aqui no serviço, a gente está falando do serviço e do Kubernetes mesmo. E daí o serviço vai ter o conjunto de pods que ele atende. Se você perceber, a gente está falando muito parecido do que é a função de um API Gateway. O API Gateway, na verdade, o grande objetivo dele é ser o entry point de rede para mapear para os seus serviços, que o papel do ingress é muito parecido com o da API Gateway. Lógico que o ingress não é um API Gateway, porque você pode querer, por exemplo, fazer exposição de arquivos estáticos, por exemplo, você pode usar um web server qualquer, por exemplo, o Nginx, fazer exposição de arquivos estáticos, e você não vai querer colocar API Gateway nesse caso.

**[02:33]** O ingress tem um propósito maior de ser de entrada de rede, não para APIs. Então, esse é um detalhe importante, quando você for servir qualquer tipo de objetos, por exemplo, de estáticos, HTML, essa parada, API Gateway não é um bom elemento para você colocar isso. Em geral, um ingress, por exemplo, que tem características do web server como o Nginx, por exemplo, vai fazer o trabalho melhor. Então, lembrando, aqui temos o ingress que tem todas as nossas regras de roteamento, chega no serviço e chega nos pods. Isso é o ingress, na verdade, é muito simples, é um ponto de entrada de disposição de coisas do protocolo HTTPS, para que pessoas externas, ou para que sistemas externos, acessem o seu cluster Kubernetes, então lembra aqui do cluster Kubernetes.

**[03:26]** E como que o Kube funciona com o Kubernetes? Qual que é a parada que a gente está falando? Quando a gente vai criar uma configuração do Kubernetes, a gente manda um objeto YAML, ou faz a chamada API do Kubernetes, por exemplo, eu quero criar um objeto do tipo ingress. Então, o que acontece nesse caso e como que o Kong interage com o ecossistema de Kubernetes nesse caso? Quando chega o developer e envia um objeto ingress para o Kubernetes, você está chamando o API server do Kubernetes, o sistema que recebe essa requinição, ele fala, opa, recebi uma requinição.

**[04:15]** Ele faz alguns cheques para ver se o objeto está íntegro, está tudo certinho, se estiver tudo certinho, ele vai disparar um evento, vai falar, opa, pessoal, chegou aqui um objeto ingress. E daí, aqui que começa a parte legal, porque daí o Kong foi lá e falou assim, cara, eu vou me adaptar ao ecossistema de Kubernetes. Então, o Kong implementou um controller, que é um modo do Kubernetes, de você integrar com o Kubernetes, usando controllers, o Kubernetes tem API de controller. Então, o controller do Kong falou, opa, alguém chegou, chegou um objeto ingress, deixa eu ver se eu estou interessado. Se tiver uma marcação, a gente vai ver essa marcação, o Kong vai falar, opa, esse é para mim.

**[05:03]** O que ele vai fazer? Ele vai configurar o Kong, o Kong API com aquela entrada que você configurou. Então, é nesse momento que a gente integra ecossistemas do Kubernetes, representado pelo ingress, o controller do Kong entende isso e transforma aquele ingress em objeto rota no Kong. Então, isso é bem legal, porque perceba que o Kong conseguiu chegar num ponto de usar muitos dos elementos do Kubernetes e criar representação e criar uma tradução para o proxy, para o Kong API Gateway. Então, o Kong proxy aqui, uma vez que o controller configura, chamando as APIs de configuração do Kong, ele configura a entrada, a rota, o plugin e tudo mais, pronto, seu API Gateway está funcionando.

**[05:52]** E aí os clientes vão chamar aqui pelo API Gateway, vão chamar pelo Kong proxy, os clientes, as suas apps, os seus desenvolvedores, os seus clientes, eles vão chamar sempre daqui, chegar no API Gateway e o API Gateway vai fazer, despachar a inscrição para o serviço. Esse fluxo aqui que a gente falou, esse fluxo na horizontal aqui, ele representa a configuração, um desenvolvedor sobe um objeto do tipo ingress, o Kong entende que esse ingress é para ele e ele configura o API Gateway. Legal, isso é bem legal porque veja como o Kong funcionou muito bem com essa parada. E como que a tradução, o que acontece, qual que é o mapeamento de objetos para Kubernetes e Kong?

**[06:42]** Então, lembra na aula passada, a gente falou dos principais elementos, então quando a gente fala de ingress, basicamente de regras de roteamento, a gente está falando do objeto rota do Kong. Então, se você quiser configurar uma rota no Kong usando o Kubernetes, muito provavelmente você vai subir um objeto ingress lá, que o Kong, através do controller aqui, lembra a gente falou, ele vai traduzir para uma rota, isso é bem legal. Quando a gente fala dos objetos service do Kubernetes, o Kong ali vai fazer uma tradução para dois, na verdade, ou potencialmente dois, é service e upstream, lembra, service e upstream, a gente está falando basicamente de abstração de rede, a gente está criando um nome, a gente quer dar um nome para que a gente consiga usar load balance e tudo mais.

**[07:32]** Então quando a gente fala de service e upstream, em geral, o objeto do Kubernetes envolvido nesse caso é o Kubernetes service, então lembra do service lá do Kubernetes, que você pode colocar node port, cluster IP, você pode colocar, enfim, load balance, você pode escolher qual é o seu tipo. E quando a gente fala dos pods do Kubernetes, lembra, é o ambiente de execução, significa o seu sistema rodando ali, a gente está falando do objeto target do Kong, então lembra que a gente falou na aula anterior que o target era o, por exemplo, poderia ser o IP de um elemento de rede, aqui seriam os pods, então você, como a gente já está acostumado a trabalhar, os pods, em geral, são muitos, então são muitos targets, então é essa tradução de objetos do Kubernetes para o Kong.

**[08:27]** Então, lembra a rota, ingress, service e upstream, a gente está falando de service e target, a gente está falando de pods. Em geral, a gente vai trabalhar mais com o ingress e com o service, a gente não vai fazer essa configuração de upstream e target, porque o Kong, o controller do Kong, vai fazer isso para a gente. Então, é isso que a gente poderia explorar nessa aula, entender como funciona o Kong, então, lembrando, a gente vai parar de usar os objetos lá do Kong, parar de usar o Conga, a gente vai começar a usar o Kubernetes para fazer essa configuração, e é importante a gente saber qual o objeto do Kubernetes e qual a tradução para os objetos do Kong. Na próxima aula, a gente vai ver um pouquinho dos modelos de deployment que a gente tem ali para o ecossistema de Kubernetes, quando a gente fala do Kong Applicator, a gente vai explorar um pouco deles para a gente entender qual é a melhor opção para a nossa empresa, enfim, do nosso contexto.

**[09:28]** Então, muito obrigado, pessoal, e até a próxima.

---

← [Principais conceitos](../m01-conceitos-basicos/f308-m01-a01-principais-conceitos.md) · [Modelos deployment kong kubernetes](../m01-conceitos-basicos/f308-m01-a03-modelos-deployment-kong-kubernetes.md) →
