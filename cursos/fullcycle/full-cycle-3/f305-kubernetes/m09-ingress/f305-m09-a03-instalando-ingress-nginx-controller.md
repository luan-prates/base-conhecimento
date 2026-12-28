---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Ingress"
aula: 3
titulo: "Instalando ingress nginx controller"
duracao: "06:25"
status: transcrita
conteudo_id: 6944
video_id: "1a93289a-eec1-4586-8692-eb8055973286"
temas: []
---

# Instalando ingress nginx controller

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Ingress](f305-m09-ingress.md)

← [Configurando aplicação no GKE](../m09-ingress/f305-m09-a02-configurando-aplicacao-no-gke.md) · [Configurando Ingress e DNS](../m09-ingress/f305-m09-a04-configurando-ingress-e-dns.md) →

## Transcrição

**[00:00]** Bom pessoal, a parada é o seguinte agora né, agora que nós já temos a nossa aplicação rodando, a gente colocou pra funcionar, tá rodando nas nuvens aí pela primeira vez, a gente vai começar a trabalhar aí com o Ingress, legal? Nós vamos utilizar o Ingress Engine Next. Como que nós vamos fazer para fazer a instalação? Existem diversas formas, uma forma que eu costumo trabalhar é utilizando o Helm, mas eu vou fazer o seguinte, eu vou digitar aqui no Google Ingress Engine Next Helm Chart, e se você perceber aqui, ele vai mostrar o installation guide do Engine Next Ingress Controller aqui, e o que você vai perceber aqui é o seguinte, que você tem a opção de fazer a instalação desse camarada, inclusive ele mostra os principais providers para você fazer a instalação, tá? Então, usando o GCE ou GKE, o Google Cloud Platform, então ele passa algumas regrinhas aqui pra você fazer, pra ele trabalhar com a parte de permissão e etc e etc, tá? Então, isso aí são alguns pontos super importantes aqui, tá? Então, o que você pode fazer? Você pode escolher o seu Cloud Provider e seguir aqui o processo de instalação e utilização do Ingress desse cara, legal? Então, essa é uma opção. A outra opção que você tem também é usando o Helm. Como eu não quero, neste momento aqui, ficar preso a Cloud Provider, eu quero dar um exemplo mais genérico, eu vou fazer isso utilizando o

**[01:42]** Helm, mas eu recomendo, quando você for rodar em produção e etc, utilize as instruções, tá? Baseado no Cloud Provider específico, porque ele vai trabalhar com a parte de permissão, ele vai fazer os ataches ali de RBAC e etc, tá? Então, eu recomendo. Nesse nosso caso, a gente vai trabalhar com esse cara aqui. Então, o que eu vou fazer simplesmente? Eu vou copiar esse cara e colar. Uma coisa é importante você saber, ele até coloca aqui, somente a versão 3 do Helm é permitida. A versão 3 é padrão hoje em dia, praticamente, tá? Antigamente a versão 2, você tinha que instalar um cara chamado Thiller lá no Cluster e etc, hoje em dia você roda essa versão 3, então você instala o Helm aí pra você. Agora, tem um ponto importante aqui que você tem que ficar ligado.

**[02:36]** Quando você dá um Helm install ingress em Ginex aqui, perceba que eu estou rodando isso aqui, ele vai instalar pra mim num namespace padrão. O que é um namespace no Kubernetes? São espaços que você acaba separando aplicações e contextos, inclusive para cada namespace, eu consigo colocar regras de permissionamento, regras de recursos computacionais, regras de quais usuários podem acessar, regras de service accounts que podem rodar. Então, isso é um ponto importante. Como a gente está nesse exemplo, eu vou rodar ele dessa forma mesmo, que ele vai instalar o ingress em Ginex ali no nosso namespace default. Mas, na vida real, isso aqui normalmente é separado num namespace chamado, sei lá, ingress em Ginex. A gente pode fazer isso, não tem problema. Mas, de qualquer forma, estou dando um copiar aqui. Uma coisa que ele vai fazer, ele vai adicionar o repositório aqui do ingress em Ginex, ele vai fazer um update e depois ele vai fazer a instalação. Então, vamos fazer aqui pra gente. Vou colar essa parada e ele vai fazer o processo aqui de instalação e perceba agora aqui que ele está dando o update, porque eu tenho já diversos repositórios na minha máquina. Então, estou atualizando aqui e provavelmente agora que ele vai fazer o update, ele vai fazer aqui o nosso processo de instalação desse cara. E prontinho, está instalado aqui na nossa máquina. Inclusive, o que ele está fazendo? Ele está dando como se fosse um

**[04:19]** template pra gente, de como nós podemos criar os nossos camaradas aqui de ingressos. Inclusive, ele fala aqui, ele dá um exemplo de www.example.com. Inclusive, se esse cara quiser rodar com o TLS e a gente vai ver isso também no próximo capítulo nosso aqui. Então, aqui que está basicamente a regrinha geral de como que a gente trabalha. Maravilha? Então, acho que é bem isso mesmo que a gente pode fazer. Como que eu posso ver se o nosso ingresso controller está rodando? Ele faz uma busca aqui pra gente saber, mas eu posso fazer simplesmente um kubectl get-service e se você olhar aqui os meus services agora, você vai ver aqui que eu tenho um ingresso controller, é load balancer e tem um IP externo. Então, isso aqui que você tem que ficar ligado. Todo mundo que for entrar pela nossa aplicação, quando a gente for trabalhar com ingresso, vai entrar através desse IP agora. Depois a gente pode até mudar esse serviço e tirar o external IP dele, porque a gente não vai precisar desse external IP mais, porque a gente vai usar só o IP aqui do nosso ingresso controller aqui pra gente. Maravilha? Então, uma vez que a gente tem esse cara aqui, tudo bonitinho instalado, também tem essa parada aqui, kubectl get-pods, você vai ver aqui que eu tenho um pod do ingresso controller aqui rodando. Por isso que normalmente a gente separa por namespace, porque meio que não tem muito sentido o ingresso ficar rodando no mesmo namespace que está

**[06:02]** rodando as minhas aplicações. De qualquer forma, está aqui rodando, então a gente instalou com sucesso o ingresso. No próximo vídeo a gente vai colocar a mão na massa, a gente vai criar o manifesto do ingresso, a gente vai fazer os testes pra ver toda essa parada aí funcionar. Maravilha? Grande abraço, até o próximo vídeo.

---

← [Configurando aplicação no GKE](../m09-ingress/f305-m09-a02-configurando-aplicacao-no-gke.md) · [Configurando Ingress e DNS](../m09-ingress/f305-m09-a04-configurando-ingress-e-dns.md) →
