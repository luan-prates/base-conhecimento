---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ingress Controller"
aula: 2
titulo: "Ingress Controller"
duracao: "09:59"
status: transcrita
conteudo_id: 786
video_id: "57f266cf-a5c0-40b0-82ba-a4f3bec06bbb"
temas: []
---

# Ingress Controller

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ingress Controller](dp06-m12-ingress-controller.md)

← [Introdução](../m12-ingress-controller/dp06-m12-a01-introducao.md) · [Configuração Local do Ingress Controller](../m12-ingress-controller/dp06-m12-a03-configuracao-local-do-ingress-controller.md) →

## Conteúdo

Link da documentação:
 https://kubernetes.io/docs/concepts/services-networking/ingress-controllers/

## Transcrição

**[00:00]** Então vamos lá, vamos entender o que é o Ingress Controller, onde ele é utilizado antes da gente começar a instalar e configurar ele, certo? Então vamos lá, vamos revisar um pouquinho o que você aprendeu até agora. Quando nós vamos rodar a nossa aplicação no ambiente Kubernetes, aqui no nosso cluster Kubernetes, nós temos ali a criação do nosso pod, certo? Eu vou ter aqui um pod, eu vou ter na verdade vários pods rodando aqui no meu ambiente, certo? E quem vai expor esse cara para mim vai ser ali o service, certo? e através do service ele vai ter o endereço de cada um daqueles pods utilizando o endpoint para fazer essa ligação e é o service que pode gerar essa comunicação com o meio externo principalmente quando a gente utiliza o service do tipo load balance que ele vai criar um um load balancer do nosso cloud provider e a gente vai ter lá o endereço ip sei lá 192 192 é local né mas enfim a gente vai ter aqui um ip 10.0.0.x aqui nós vamos ter um ip público para acessar a nossa aplicação mas o que que acontece aqui aqui beleza eu tenho uma aplicação na onde eu fiz ali um de pó e me descrever o réptil cassete todos os elementos necessários mas quando a gente está no ambiente cobernet não a gente não vai ter só

**[01:42]** uma aplicação que a gente vai querer expor a gente vai ter uma porrada de vai ter várias aplicações então cada serve se aqui que eu criar se eu criar aqui um serviço certo botar aqui svc é estiver aqui outro serviço não tiver aqui outro serviço para poder é expor as minhas aplicações vamos dizer aqui que eu vá expor aqui cada um eu vai expor aqui é cada pode cada pode aqui é separado que que vai acontecer cada serviço desse vai ter um IP público vai ter que vai ser criada em um ou de balança do meu Cláudio provar e eu vou ter que pagar por isso, porque quando a gente fala num ambiente de cloud, cada recurso que eu crio, ele é cobrado ali na minha conta.

**[02:33]** E eu não sei exatamente quanto custa um IP público para cada cloud provider, mas vamos botar aqui que seja algo em torno de 50 dólares cara, 50 doletas aqui que você vai pagar por mês pra ter ali o seu IP público só aqui já são 150 dólares e aí conforme você vai aumentando você vai tendo ali mais custo, fora isso fora essa questão do custo tem também a questão de usabilidade porque não acessar esses serviços eu vou ter que acabar acessando via ip na cada um vai ter aqui o seu ip público não vai ter aqui o ip e normalmente quando a gente vai acessar uma aplicação vai acessar um site a gente gente não coloca lá o IP.

**[03:25]** Eu não digito lá no meu browser o endereço IP, os quatro números do endereço IP para poder acessar uma aplicação ou um site, um portal, enfim. A gente utiliza o quê? A gente utiliza domínio. www.fabricioverones.com.br Eu coloco aqui o endereço do portal, o endereço do site. Não vou colocar ali o IP. E o Ingress Controller serve justamente para isso, IP. E o Ingress Controller, ele serve justamente para isso, para facilitar a comunicação externa das aplicações que estão ali dentro do cluster Kubernetes. Por quê? O que vai acontecer aqui? Quando eu crio o Ingress Controller, esses meus services, deixa eu até puxar um pouquinho mais para cá, mas esses meus services, eles deixam de ser expostos publicamente e aí eu vou ter aqui o meu ingress controller certo?

**[04:33]** opa, deixa eu aumentar aqui, ficou péssimo deixa eu botar aqui melhor eu vou ter aqui o meu ingress controller certo? e esse cara ele vai fazer a comunicação com o meio externo e vai redirecionar aqui para os meus serviços eu vou conseguir acessar as minhas aplicações só que agora utilizando o domínio porque aqui junto com o ingress controller eu vou ter os ingress os ingress vão ser as regras de rotas para cada service então quando eu colocar aqui meu domínio opa nossa tô péssimo hoje escrevendo mas quando eu colocar aqui meu domínio colocar aqui meu domínio ponto com ponto br que vai acontecer ao invés dele só bater aqui no inglês controle ele vai bater no inglês controle vai ler aqui as regras de rota para ver se tem alguma alguma regra de rota para esse domínio aqui e ele vai fazer o redirecionamento ali para o service que está configurado na regra do ingress.

**[05:48]** Então esse cara ele faz com que eu tenha uma usabilidade melhor do meu cluster kubernetes que eu consigo utilizar domínio ao invés de ip para poder acessar as minhas aplicações e ele também vai trazer para mim economia na hora de fazer ali o setup do meu curso com o berete porque ao invés de ter um um IP público para cada serve esse aqui da minha das minhas aplicações no meu curso com o berete eu vou ter um só que vai apontar para o inglês controle então eu vou economia, vou trazer melhor usabilidade e vou trazer também melhores configurações para o comportamento da minha aplicação. Porque no Ingress Controller, você pode ter diversas outras configurações, como Rate Limit, você pode limitar o número de acessos ali de um determinado IP você pode criar otimizações em relação a métricas e observabilidade você vai ter diversos recursos a mais o ingress control aqui ele funciona muito parecido na verdade o conceito é o mesmo do proxy reverso. Então, quem já conhece sobre Nginx, sobre o próprio Traffic, que também é um proxy reverso, ou HProxy, o conceito aqui é o mesmo.

**[07:15]** Inclusive, eu tenho diversos Ingress Controllers que eu posso utilizar no Kubernetes. Inclusive, eu tenho aqui Ingress Controller baseado no Nginx, no Hproxy e por aí vai, deixa eu mostrar aqui, aqui ó eu tenho a página do Ingress Controller e eu posso utilizar aqui ó vários Ingress Controllers diferentes eu posso utilizar aqui o AKS tem lá o seu próprio Ingress Controller, o IBABA Apache tem o Ingress Controller também o Cil o seu próprio Ingress Controller, o IBABA Apache tem o Ingress Controller também O Cilium tem o Ingress Controller Se a gente olhar aqui mais embaixo Hproxy tem o Ingress Controller O Kong também tem o Ingress Controller Que funciona como O API Gateway Tem aqui, cadê o do Nginx? O do Nginx não está listado aqui Deixa eu dar uma olhada aqui Rapaz, tiraram aqui o NGINX que sacanagem ah não tá aqui ó NGINX ingress controller bom e tinham que ter né porque esse aqui inclusive foi criado pelo Kubernetes que é o que a gente vai utilizar mas você pode utilizar aqui não só um, mas vários Ingress Controllers na solução.

**[08:25]** Pô, Fabrício, então quer dizer que eu posso ter aqui não só um Ingress Controller, mas ter mais de um aqui para poder fazer esse redirecionamento? Pode, sem problema nenhum. Por que você pode fazer isso? Porque cada Ingress Controller tem as suas particularidades. fazer isso porque cada inglês controle tem as suas particularidades e você pode precisar de recursos de um inglês controle uma determinada aplicação tua de outro inglês controle para uma outra aplicação então você pode ter vários é lógico cada um vai gerar um ip público aqui diferente pra você utilizar mas você pode utilizar aqui sem problema nenhum que você vai é ter vários ganhos em relação a isso você utilizar o inglês controle específico para sua aplicação mas é não não necessariamente você vai fazer isso o tempo todo se você tiver um inglês controle que atende todos os requisitos de todas as suas aplicações utiliza ele que vai dar bom não tem problema nenhum certo mas eu vou te mostrar aqui como trabalhar com vários e como configurar corretamente certo mas agora eu quero que você entenda a importância do inglês controle e as opções que você tem aqui de inglês controle inclusive esse link aqui vai estar embaixo na plataforma para você dar uma olhada aqui nas opções certo então agora que você entendeu o que que é o ingress controller vamos aprender a configurar ele no cluster kubernetes

---

← [Introdução](../m12-ingress-controller/dp06-m12-a01-introducao.md) · [Configuração Local do Ingress Controller](../m12-ingress-controller/dp06-m12-a03-configuracao-local-do-ingress-controller.md) →
