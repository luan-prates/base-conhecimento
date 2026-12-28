---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Resources e HPA"
aula: 4
titulo: "Criando e configurando HPA"
duracao: "09:09"
status: transcrita
conteudo_id: 6872
video_id: "5ff79b11-c4ab-4989-8ca3-ac9f4d1cd302"
temas: []
---

# Criando e configurando HPA

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Resources e HPA](f305-m07-resources-e-hpa.md)

← [Aplicando deployment com resources](../m07-resources-e-hpa/f305-m07-a03-aplicando-deployment-com-resources.md) · [Versão da imagem para o teste de stress](../m07-resources-e-hpa/f305-m07-a05-versao-da-imagem-para-o-teste-de-stress.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai chegar naquele ponto super importante. Como que eu faço para escalar, afinal de contas? E é por isso que nós vamos utilizar um camarada muito bacana chamado de HPA, Horizontal Pod Outscaler. Esse camarada é o responsável por ficar pegando aquelas métricas, verificando como que está o tráfego e como que está o CPU, como que está a memória e baseado nesse caso que a gente vai falar sobre CPU, esse camarada vai olhar e ele vai começar a provisionar novas réplicas para a gente, para a gente conseguir trabalhar. Então isso aí para a gente é muito, mas muito importante mesmo.

**[00:46]** Então HPA, Horizontal Pod Outscaler. Agora um grande, eu derrubei até as coisas aqui. Agora um ponto importante para você saber, o HPA ele não usa apenas a CPU como ponto de escala ou não, você pode utilizar mais métricas ao mesmo tempo inclusive métricas customizadas. Por outro lado, isso aí vai depender muito do tipo de aplicação e eu vou dizer pra você que na maioria das vezes apenas o HPA de CPU vai funcionar, a não ser que você tenha um caso muito especial. De qualquer forma, o que eu quero mostrar pra você hoje aqui é em relação ao HPA que a gente vai trabalhar com utilização de CPU. Se algum dia você precisar utilizar outras formas, saiba que existe, a documentação do kubernetes dá diversos exemplos, inclusive como você consegue criar métricas personalizáveis, customizadas para você juntar aí no seu HPA.

**[01:49]** De qualquer forma, eu quero mostrar pra você agora aqui na prática como que você vai fazer para utilizar o HPA e ajudar em todos esses aspectos para o seu processo de escala. E a partir de agora então nós vamos fazer algo muito complexo. Eu vou criar um novo arquivo chamado HPA. Estou brincando em relação ao complexo, porque você vai verificar que é mais fácil do que você imagina. Eu vou colocar a API version e agora que a API version é autoscaling barra v1, o kind é horizontal pod autoscaler. Esse é o HPA, horizontal pod autoscaler. Vou dar um nome para o meu HPA, que eu vou chamar de go-server-hpa. Vou fazer agora a especificação. E nessa especificação é bem interessante e eu gostaria que você prestasse muito atenção. Por quê? Porque o primeiro ponto dessa especificação a gente vai falar em qual é o alvo que a gente está mirando para esse HPA funcionar. E nesse nosso caso é o nosso deployment. É isso mesmo, a gente vai trabalhar com o nosso deployment. Eu não vou mirar no pod, eu vou fazer no deployment que gerencia a réplica 7, que gerencia a quantidade de pods que eu vou manter funcionando.

**[03:15]** Então para isso eu vou colocar scale target ref aqui pra mim. E esse cara aqui eu vou falar qual é o cara que eu quero targetar, vamos dizer assim, para a gente escalar esse camarada. Então nesse caso aqui eu vou colocar API version apps barra v1. Estou falando aqui qual que é a API que a gente está utilizando desse cara. Eu vou falar o name desse cara, que eu vou falar que é o go-server. Eu vou falar o tipo desse cara, que ele é um deployment aqui para mim. E agora que eu já falei qual é o cara que eu vou utilizar para escalar, qual é o cara que eu quero escalar, eu vou colocar o seguinte, min réplicas. Eu vou falar qual que é o número mínimo de réplicas que o HPA vai utilizar.

**[04:05]** Então se eu colocar um, ele vai deixar pelo menos eu utilizar uma réplica. Na prática, em produção, você nunca vai trabalhar apenas com uma réplica nos seus pods. Vai trabalhar no mínimo duas, porque se uma cair a outra está no ar. Mas normalmente eu recomendo mais. Então de qualquer forma você nunca vai utilizar menos que duas réplicas. Agora aqui eu vou colocar max réplicas. E aqui eu vou colocar, por exemplo, 5. Então o que significa? O meu HPA começa a escalar, escalar, escalar, mas quando der 5 réplicas, ele não escala mais. Eu coloco um limite, senão ele vai sair criando desenfreadamente um trilhão de réplicas e eu não quero que ele faça isso. O HPA utiliza inclusive um algoritmo, está bem descrito esse algoritmo lá na documentação do Kubernetes, de como que ele trabalha para adicionar e remover de acordo conforme ele vai chegando na métrica que ele quer trabalhar. Então isso é nível de curiosidade, saiba que no site do Kubernetes está isso. No nosso caso eu quero ver isso mais na prática aqui com a gente. Então o que eu vou fazer? Eu vou colocar aqui, Target CPU Utilization Percentage.

**[05:24]** Então aqui eu vou falar quando ele chegar, por exemplo, na utilização de CPU, por exemplo, de 30%, eu vou começar o processo de escala. Se ele tiver menos e eu tiver escalado, ele vai diminuir meus pods. Se ele tiver mais de 30% e ele vai perceber que está ficando um tempinho ali 30%, o que ele vai fazer? Ele vai começar a escalar. Eu estou colocando esse número baixo aqui de 30% no final das contas, porque é exemplo, normalmente eu trabalho em torno de 75%, 80%, depende muito do tempo que o seu pod demora para subir. Porque se você colocar, por exemplo, 90%, até ele gerar um novo pod, até esse pod ficar pronto para ele estar no ar, às vezes já não deu muito tempo. Então, por conta disso, eu sempre coloco 75%, 80% para que quando ele atingir esse limite, o Kubernetes já vai criando um novo pod para a gente e o pod vai ficar pronto mais na hora, mais cedo, para que a gente consiga trabalhar. Legal? Então essa é uma dica também aí para você. Bom, eu acho que é isso para a gente conseguir trabalhar com o HPA. O que eu vou fazer agora? Eu vou dar um kubectl apply-f k8s hpa. Vou criar aqui o nosso HPA. Opa, eu acho que eu fiz alguma besteira. Foi algum erro de typo. Horizontal Pod Auto Scaler.

**[06:59]** Prontinho. Criou o nosso HPA. Agora eu vou dar um kubectl get-hpa. E nesse momento ele vai trazer aqui o nosso HPA criado. Agora preste bem atenção. Aqui é o nome do HPA. Ele está falando aqui que ele vai utilizar o GoServer, o deployment GoServer como referência. E o target, esse aqui é um ponto importante. Aqui ele vai falar, olha, o 75% é aonde que eu vou começar a agir. E nesse momento ele vai falar quanto que a gente está utilizando de CPU nesse momento, para a gente ter uma ideia. Quando esse número passar de 75, ele vai adicionar mais pods. Aqui ele fala o mínimo de réplicas, uma, máximo de réplicas e quantas réplicas ele está utilizando no momento. Wesley, por que está num non?

**[07:49]** Porque a gente acabou de criar. Ele demora às vezes um, dois minutos para ele conseguir pegar aquelas métricas do metric server, para conseguir botar aí para dentro do Kubernetes. Legal? Então vou dar um get-hpa aí. Agora sim, a gente já tem, ele já está conseguindo pegar as métricas e nesse momento ele fala, olha, está usando 0% de CPU, então vou manter aqui com uma réplica. Então esse é o ponto. Eu coloquei 75, eu vou colocar aqui 30 ou 25% somente para não ficar um número muito alto, senão a gente não vai conseguir fazer a nossa aplicação Go a trabalhar. Legal? Go é muito rápido, então a gente não quer que ele utilize tanto o CPU. Bacana?

**[08:35]** Então essa aqui é a ideia, galera. Nosso próximo vídeo, o que eu vou fazer? Eu vou utilizar uma ferramenta para a gente fazer um teste de estresse no nosso pod, no nosso service que vai ficar acessando a nossa aplicação e daí adivinha o que vai acontecer? A gente vai começar a usar a CPU e eu quero mostrar para você o HPA funcionando. Maravilha? Então te vejo aí no nosso próximo vídeo.

---

← [Aplicando deployment com resources](../m07-resources-e-hpa/f305-m07-a03-aplicando-deployment-com-resources.md) · [Versão da imagem para o teste de stress](../m07-resources-e-hpa/f305-m07-a05-versao-da-imagem-para-o-teste-de-stress.md) →
