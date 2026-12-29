---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Estratégias de Deploy"
aula: 9
titulo: "Exemplo Canary"
duracao: "12:31"
status: transcrita
conteudo_id: 195
video_id: "e5aec8e0-92fe-4b2f-b842-8b9fe2469645"
temas: []
---

# Exemplo Canary

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Estratégias de Deploy](dp15-m25-estrategias-de-deploy.md)

← [Canary](../m25-estrategias-de-deploy/dp15-m25-a08-canary.md) · [Introdução](../m26-traefik/dp15-m26-a01-introducao.md) →

## Transcrição

**[00:00]** Agora nós vamos ver o Canary Deployment, que consiste em entregar de forma bem gradativa, com uma amostragem bem baixa, no ambiente já de produção, e conforme estiver dando certo, aumentar esse número de amostragens até ter 100% da minha nova versão no ar. Então vamos lá, eu tenho aqui novamente aquele projeto base, aquele deploy base que usamos nos exemplos anteriores e eu também vou fazer algumas alterações aqui igual eu fiz no blue-green, eu vou ter que criar um outro deployment também, agora eu vou também agora vou colocar aqui ó o v1 colocar aqui o v1 certo vou colocar aqui também no meu match label o version opa version colocar aqui também o v1 e agora também aqui embaixo eu vou colocar o V1, certo?

**[01:08]** Feito isso eu vou mudar aqui o nome do meu arquivo Beleza Copio e colo, eu vou ter que fazer uma cópia Eu vou ter que rodar aqui o V2 também em paralelo Eu vou ter ali o V1 e o V2 e vou ter que controlar ali o número de réplicas, vou até já começar aqui com o número de réplicas do v2 com 1, vou mudar aqui o v1 em todos esses caras botando pro v2, aqui mantém v2 e v1 porque é do API version, aqui no Cephs eu não mudo porque ele vai coletar os pods das duas versões eu quero que ele faça isso diferente do que eu fiz no AB e o ingress também executar aqui, kubectl apply f, vou colocar o deployment da versão 1 o meu ingress e o meu service beleza, executo aqui criou, kubectl get pods tá lá criando, eu vou executar aqui o meu comando do curl como eu fiz as outras vezes, está lá pegando versão 1 de boa e agora vamos dar uma olhada lá no grafana, o grafana já está começando a coletar aqui os dados lineares e a gente ver essa troca de versão gradativa utilizando o Canary Deployment.

**[02:51]** Aqui, beleza, já está aí com uma mostragem bacana. Eu vou agora fazer o processo de atualização da minha versão. Vou voltar aqui para o meu VS Code e vou fazer o deployment aqui da minha aplicação, no caso aqui do meu V2, utilizando aqui a imagem 2. Eu vou fazer ao mesmo tempo o seguinte, eu vou diminuir a quantidade de réplicas aqui do V1, porque eu quero colocar 10%, então eu quero colocar 9 de 1, no caso aqui do V1, porque eu quero colocar 10%. Então, eu quero colocar 9 de 1, no caso aqui do V1. E aqui, eu vou colocar 1, totalizando aqui 10 réplicas. Então, eu vou ter 10% de carga indo para o V2.

**[03:39]** Para isso, eu já faço aqui o Apply do meu V1, que vai fazer a alteração no número de réplicas, e eu também faço aqui do meu v2, criando o meu deployment aí com a versão 2. Aplico, aí configurou aqui e criou, executo aqui, kubectl, get pods, tá lá, terminou o 1 e já criou aqui o da minha v2 vamos ver o comportamento e já tá aqui rodando se eu colocar aqui o meu clã ele vai alternando em algum momento ele vai achar aqui um v2 da vida que passou aqui um v2 v1 uma porrada de V1 Depois V2 E ele vai fazer esse balanceamento Aqui já deu uma aumentada Aqui no V2 E no V1 aqui deu uma diminuída Aqui ó Quantidade de requisições vai aumentando E ele vai ficar aí Em 10% mais ou menos Vai dar uma oscilada Mas vai ficar aí mais ou menos em 10% a minha V2 e 90% na minha V1.

**[04:51]** Então, beleza, está lá rodando, está tudo ok, eu posso ir aumentando esse cara aos poucos. Deixa ele estabilizar aqui e eu vou aumentar gradativamente. Olha lá, deu uma diminuída aqui, deixa ele dar uma estabilizar aqui e eu vou aumentar gradativamente e a de uma diminuída aqui deixa ele dar uma estabilizada e vamos ver aqui ó e a aumento aumentou um pouquinho daqui a pouco ele estabiliza ela já deu uma estabilizada nos valores aqui ó no próximo mês já ficou estável eu vou aumentar um pouquinho vou botar agora 7030 vou botar aqui quantidade do meu V2 e aqui 7 do meu V1. gráfico eu já vou ter aqui um aumento olhando aqui nas requisições o número de v2 já vai aumentar aqui em relação ao v1 já deu uma aumentada vamos dar uma olhada aqui já tá aumentando um pouquinho vai aumentar gradativamente aqui ó já aumentou já tá aumentando e isso estou em produção estou executando em produção os dois em paralelo e fazendo os testes vendo se tá tudo certo seu comportamento tá ok está tudo certinho uma boa

**[06:35]** ela já bateu aqui deixa ele estabilizar aqui no gráfico aumentou um pouco foi aumentando estabilizou aqui aí aumentou quando eu chavei para aumentar 70 30 a beleza a coco de novo um pouquinho maior a está estabilizando a diminuindo aqui agora eu acho que estabilizou deixa ver como é que vai ficar aqui o próximo já está mais linear certo de uma equivalência aqui só mudou um pouquinho né vamos ver aqui o próximo oscilou um pouquinho está pegando ainda as amostras já deu uma já deu uma equilibrada aqui nas requisições. Eu vou aumentar agora para 5050. Vou botar aqui 5 e aqui 5 também. Então agora é 5050. Apliquei, dou um get pos, vai terminar.

**[07:50]** do get pod vai terminar aqui eu já tenho a 5 e aqui eu vou ter 5 também deixei terminar de eliminar aqui eliminando ainda dois tá morando para eliminar esses caras deixa eu ver como é que tá o gráfico lá e já tá aumentando de novo deixa eu ver se ele já eliminou 5050 aqui ó v2 com 5 e aqui com 5 também o número de requisições aqui vai fazer uma troca mais uniforme e vamos dar uma olhada aqui como é que tá lá tá praticamente igual a 50 e 50 deixa ele 50, 50.

**[08:43]** Deixa ele... Deixa passar mais tempo pra ele ficar mais equivalente. Dá uma estabilizada no meu direcção. Aqui, ó. A mudança é muito pequena, né? É mais ali por conta do algoritmo de balanceamento. Vai ter sempre ali um dia um pouquinho mais, um pouquinho menos. Mas a amostragem ali é basicamente 50% olha lá, está mais ou menos aqui em 50% beleza? mais uniforme agora eu posso fazer a troca para 7030 de novo só que botando aqui sete da versão nova e três da versão é mais antiga eu aplico e vai trocar aqui também ó já tá matando opa, já está matando também e agora ele vai mostrar aqui o 2 predominante no gráfico ele não vai nem mostrar mais a barra do verde, porque o verde já vai estar com menos aqui já está acontecendo isso agora se eu tirar a barra botar a linha, a linha já vai mostrar aqui a troca desse cara.

**[10:12]** No caso aqui está com barrilhinha, mas o verde já não está mais aparecendo na barra. Se eu tirar a barra, o verde já está aqui bem menor. Por quê? Porque o verde é a minha versão 1. Está com 30% enquanto o outro está com 70%. Agora eu vou fazer a troca aqui total. Vou chavear aqui o meu 1 para 0. Eu posso botar aqui quantidade 0 de réplicas e eu posso colocar aqui 10 vem aqui aplico apliquei está terminando com os outros 3 e aqui eu só tenho v2 olhar no gráfico já vai eliminar o número de requisições do meu verde da minha v1 vai diminuindo gradativamente.

**[11:07]** E eu consigo fazer essa entrega da minha nova versão aos poucos, com amostragem, gradativamente, até que chega um momento que, cara, não tem mais a versão anterior, só tem a versão mais atual. Olha lá, já está dimin diminuindo vai chegar um ponto aqui que não vai ter mais nada botar aqui a barra aqui eu consigo ver essa mudança gradual ele vai diminuindo até chegar até quase zero vai chegar aqui com zero se eu olhar aqui nas minhas requisições tudo com v2 porque já não tem ela já não tem mais a v1 então meu deployment aqui o canary foi feito com sucesso eu posso chegar agora aqui no meu kubectl executar kubectl delete f deployment v1 deleto acabou já não tenho mais ele aqui kubectl get all só tem a minha v2 aqui meu deployment da v2 e os meus pods concluindo o canary deployment bota aqui tira as barras lá já tá zerado a minha versão 1

---

← [Canary](../m25-estrategias-de-deploy/dp15-m25-a08-canary.md) · [Introdução](../m26-traefik/dp15-m26-a01-introducao.md) →
