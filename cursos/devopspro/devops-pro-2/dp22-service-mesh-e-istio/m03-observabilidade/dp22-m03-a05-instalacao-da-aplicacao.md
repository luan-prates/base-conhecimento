---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Observabilidade"
aula: 5
titulo: "Instalação da Aplicação"
duracao: "05:55"
status: transcrita
conteudo_id: 1406
video_id: "0b316102-4f54-49da-8621-ae4534f14bcc"
temas: []
---

# Instalação da Aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Observabilidade](dp22-m03-observabilidade.md)

← [Instalação do Istio](../m03-observabilidade/dp22-m03-a04-instalacao-do-istio.md) · [Como Habilitar Métricas](../m03-observabilidade/dp22-m03-a06-como-habilitar-metricas.md) →

## Transcrição

**[00:00]** Agora, vamos fazer aqui a instalação da nossa aplicação, que vai ser a aplicação Bookinfo, que a gente utilizou aqui até agora. Com a diferença que, como agora o foco é a questão da observabilidade, eu já deixei aqui, junto com o manifesto da aplicação, eu já deixei aqui também Destination Rule, Virtual Service, Gateway, tudo já configurado. Você pode dar uma olhada. aqui depois para você ver como é que foi estruturado. Eu deixei aqui alguns comentários também, mas não se preocupa, porque a gente ainda vai voltar para tópicos de tráfego, tem questões mais avançadas para ver. Eu quero que você foque aqui nesse momento na questão da observabilidade. Por quê? Porque quando a gente for para os tópicos avançados de tráfego de rede, eu quero que você também veja as métricas em conjunto.

**[00:55]** Sacou? Então, por isso que tem esse corte ali na questão do tráfego, porque eu quero que você veja tudo isso na prática, as questões avançadas de tráfego também junto com a observabilidade, porque as coisas se conectam. Então, vamos lá. Eu vou abrir aqui. Esse cara vai ser bem simples. Eu vou abrir aqui direto o terminal e vou executar tudo. kubectl apply menos f e vou passar aqui tudo para ele criar. Olha lá, beleza. Ele já criou aqui pra mim, certo? Já criou aqui tudo pra mim. E aí, eu posso testar agora tanto a aplicação quanto também a minha stack de observabilidade. E o legal é que o Istio CTL, ele tem aqui um recurso que me dá um atalho para poder acessar o Kiari, o Grafana, o Jaeger e o Prometheus. Eu posso executar aqui, Ixio CTL dashboard. Deixa eu ver aqui, Grafana.

**[01:57]** E aí eu já vou ter acesso direto para o Grafana. Ele já acessa direto o Grafana. Se eu executar aqui também o Istioctl dashboard prometheus, ele já vai deixar eu acessar o prometheus aqui também direto. Se eu pegar o Jaeger, ele vai também permitir eu acessar direto o Jaeger. Isso facilita muito. o acesso aqui aos recursos do meu cluster em relação à observabilidade. Então, você pode testar. Você apareceu, já está funcionando, está tudo certo. E aí, a aplicação, a gente vai fazer o seguinte. Vamos executar aqui o kubectl get service. Vamos pegar aqui o service.

**[02:58]** "-n isto system", certo? Vou pegar aqui, cadê? Aqui ó, o ingress gateway. Vou pegar aqui esse nome do serviço e eu vou fazer um port forward, porque a gente está trabalhando aqui localmente. Então, kubectl port forward. Deixa eu pegar aqui o nome do meu service, né? Service, beleza. A porta Caramba, acabei não pegando aqui. Deixa eu copiar aqui de novo. Faz certo que dá certo, né? Acabei limpando aqui e não peguei. Agora, pegar aqui. Vou colar aqui, beleza. A porta que eu vou utilizar vai ser a porta 80. Porta 80, né? Óbvio, né? Porta HTTP. Aí, aqui no caso, eu vou botar a porta 80 do Ingress Gateway e a porta 8080 da minha máquina local. Só pra eu não utilizar a porta 80, porque aí eu preciso ter privilégio aqui de root e tal. Eu não quero. Tô testando local, tá tudo certo.

**[04:02]** Se você estiver utilizando um ambiente de cloud, esse cara aqui provavelmente vai estar liberado, vai ter o IP publico e você vai utilizar normalmente. Eu não vou entrar aqui a fundo em relação a Kubernetes. Ah, faltou aqui o namespace Istio system, certo? Beleza. E aí, vamos lá agora. Deixa eu ver aqui. Se eu colocar aqui agora localhost 8080. Beleza? Não está acessando. Por quê? Porque eu preciso botar aqui o barra product page, que vai ser o meu ingress gateway. Beleza? Pô Fabrício, mas lá atrás a gente colocou o domínio, né? Eu coloquei lá o domínio reviews.fabricio.local e tal. Pô, aqui eu tô acessando direto o local host? É, por quê? Porque aqui, se você reparar no manifesto do Gateway, aqui ó, eu defini aqui que ele vai funcionar com qualquer host.

**[05:03]** tá eu posso fazer isso a gente vai ver isso mais pra frente eu posso fazer isso mas não é uma boa prática o ideal é você colocar em um domínio realmente pra deixar separado o gateway porque você vai trabalhar com domínio mas aqui ambiente de estudo tá tudo certo então vai funcionar de boa que no virtual service mesma coisa e aqui já tá tratando o product page então tá tudo certo vai funcionar ok então a lá Beleza, estou fazendo aqui, o review já está atualizando. Então, a gente tem Cluster Kubernetes, Istio configurado, stack de observabilidade e aplicação rodando. Vamos agora ver individualmente cada uma dessas ferramentas, coletando as informações de observabilidade e depois a gente vai conectar isso tudo.

---

← [Instalação do Istio](../m03-observabilidade/dp22-m03-a04-instalacao-do-istio.md) · [Como Habilitar Métricas](../m03-observabilidade/dp22-m03-a06-como-habilitar-metricas.md) →
