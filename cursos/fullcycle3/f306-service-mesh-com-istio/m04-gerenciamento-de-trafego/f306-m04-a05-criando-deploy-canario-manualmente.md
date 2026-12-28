---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 5
titulo: "Criando deploy canário manualmente"
duracao: "05:59"
status: transcrita
conteudo_id: 7061
video_id: "adfcebc9-ea1c-4ebc-905e-0b9d09008170"
temas: []
---

# Criando deploy canário manualmente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Criando versões de deployments](../m04-gerenciamento-de-trafego/f306-m04-a04-criando-versoes-de-deployments.md) · [Criando deploy canário em segundos com istio e kiali](../m04-gerenciamento-de-trafego/f306-m04-a06-criando-deploy-canario-em-segundos-com-istio-e.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, a gente conseguiu botar para rodar duas versões, ali para a gente, dos nossos deployments e a gente conseguiu ver, inclusive no Kiali, isso aí rodando mais ou menos 50 e 50. A gente colocou também ali na parte do metadata a parte de version, para que a gente consiga ter mais visibilidade ali na hora que a gente está trabalhando no Kiali. Que é mais ou menos isso aqui no final das contas, né? É esse o nosso ponto que a gente acabou chegando, legal? Agora, o negócio é o seguinte pessoal, vamos imaginar que esse cara aqui ó, essa minha versão A, é o meu software que está rodando e essa minha versão B, é um experimento que eu estou fazendo, que eu quero ver como que esse cara se comporta.

**[00:51]** Então, existe um tipo de deployment, que é chamado de Canary Deploy, o Deploy Canary. O que esse cara faz no final das contas? Ele consegue fazer um split das versões, para que eu consiga controlar a quantidade de tráfico que eu vou mandar para cada versão. Então, nesse meu caso aqui, o que eu quero fazer? Eu quero fazer algo que me ajude a fazer esse split. E se você perceber, o Kubernetes não tem muita ferramenta para você fazer isso. Então, você tem que fazer meio que uma adaptação. Como assim? Vamos imaginar o seguinte, eu vou chegar aqui e eu vou bater aqui, e eu vou falar que esse cara aqui, eu tenho nove réplicas, quer dizer, eu vou colocar que esse cara aqui, eu tenho oito réplicas, legal? E nesse cara aqui, adivinha o que que eu vou fazer? Eu vou falar que nesse cara aqui, opa, eu tenho duas réplicas, ok?

**[01:58]** Então, o que está acontecendo? Eu vou ter dez pods, sendo que oito da versão A e dois da versão B. Então, vamos fazer isso aqui para a gente botar para rodar. Então, eu vou dar um apply aqui para a gente, e agora eu vou esperar esses pods subirem, getto, então ele está criando esses pods aqui para mim, vai criar dois pods na versão A, na versão B, e oito pods na versão A. Então, vamos aguardar esses caras subirem. Aqui, então eu tenho um pod na versão B, outro pod na versão B, e todos os outros na versão A aqui da minha aplicação. Agora, novamente, eu vou soltar o meu while igual a true, e você vai começar a perceber que, bom, é melhor ver lá no Kiali, porque a gente vai ter uma visualização um pouco melhor em relação a isso. Então, vamos fazer o seguinte, vamos lá no Kiali, vamos aguardar e ver como é que esse cara aqui acaba saindo. Olha só, aqui para a gente. Inclusive, deixa eu só confirmar qual a versão que eu fiz mesmo, tá? Então, em index B eu coloquei duas réplicas, em index A eu coloquei, tá, perfeito. Então, vamos lá. O que que vai começar a acontecer? Mais ou menos isso que a gente está esperando. A gente vai começar a ter mais tráfego para os pods com a versão A, do que para a versão B, ok? Em tese 80-20, que é mais ou menos isso que o Kubernetes, ele vai começar a fazer essa distribuição. Como a distribuição na média é similar,

**[03:38]** então, em tese, é para eu ter 80% para 20, tá? Nunca vai bater exatamente certinho, mas daqui a pouco você vai ver que vai começar a, ao passar do tempo, você vai começar a perceber que ele vai começar a bater perto de 80% e outro lado, perto de 20%. Então, somente de você fazer isso aqui no Kubernetes, você tem uma espécie de deploy canário, né? Porque eu estou conseguindo mandar para uma versão, ó, é 20% e 79, porque eu estou conseguindo manter, né, esse meu sistema acessado apenas 20% das vezes e agora eu consigo testar o comportamento desse cara. Se a coisa começar a ficar bacana, estiver ok, eu posso ir mudando, né? Eu posso mudar para 70%, 60%, 50% ou até mesmo virar totalmente o jogo aqui para mim, tá? Então, ele sempre vai ter um pouco essa variação, né? Nunca vai ser exato, mas é mais ou menos isso que vai acontecer. Então, esse aí é o nosso principal ponto de quando a gente está fazendo um deploy canário, usando o que a gente tem no Kubernetes e não estamos falando nada de isso, tá? No final das contas, tá? Deixa eu colocar nos últimos cinco minutos. É que não bateu cinco minutos ainda, né? Ele não tem nos últimos dois minutos, senão a gente ia perceber que ele ia ficar mais próximo ainda do tempo que a gente estava imaginando. Então, o grande ponto é o seguinte, com isso a gente consegue ter esses tipos de recursos, mas você concorda comigo que esse negócio cheira um pouquinho de gambiarra? Cheira um pouquinho, né? Porque você fica controlando ali na mão a quantidade somente para você

**[05:20]** testar. Seria muito legal a gente ter uma forma um pouquinho diferente para a gente conseguir criar esses tipos de deployment, tá? E o Ito, ele tem um recurso especificamente para fazer esses tipos de controle de tráfego. E o mais legal de tudo isso é que para a gente rolar essa parada, a gente tem que ter um virtual service e também a gente tem que ter o quê? Uma destination rule, legal? Então, nos próximos vídeos, a gente vai botar isso aqui para rodar, para ficar um pouquinho mais fácil para a gente trabalhar. Maravilha? Espero que você tenha gostado, até agora tem muita novidade, olha que legal, bateu aí 80-20 mesmo. Então, é isso aí galera!

---

← [Criando versões de deployments](../m04-gerenciamento-de-trafego/f306-m04-a04-criando-versoes-de-deployments.md) · [Criando deploy canário em segundos com istio e kiali](../m04-gerenciamento-de-trafego/f306-m04-a06-criando-deploy-canario-em-segundos-com-istio-e.md) →
