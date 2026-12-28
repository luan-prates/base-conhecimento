---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 3
titulo: "Resumindo conceitos"
duracao: "05:05"
status: transcrita
conteudo_id: 7059
video_id: "3fd2074d-889a-4218-be35-ca847653d798"
temas: []
---

# Resumindo conceitos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Conceitos básicos](../m04-gerenciamento-de-trafego/f306-m04-a02-conceitos-basicos.md) · [Criando versões de deployments](../m04-gerenciamento-de-trafego/f306-m04-a04-criando-versoes-de-deployments.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, a gente falou como que funciona essa jornada, desde quando uma requisição bate e entra através do Ingress Gateway, até essa requisição, no final das contas, ser enviada até o seu destino, passando pelos virtual services, pelo Destination U, até batendo o nosso workload. Legal? Agora, o que eu quero fazer aqui com você? Eu quero simplesmente reforçar esses conceitos para a gente entender como é que eles são, como que esses caras funcionam de forma geral. Legal? Então, o seguinte, o primeiro conceito é o Gateway. O que acontece? O Istio tem dois tipos de Gateway. Ele tem o Ingress Gateway e ele tem o Egress Gateway. Ambos são formatos de Gateway, mas um controla o tráfego que vai entrar na nossa aplicação e outro controla o tráfego que vai sair da nossa aplicação. Legal? Então, o que é um Gateway?

**[01:03]** Ele gerencia a entrada e saída do tráfego, trabalha nos layers de 4 a 6, garantindo o gerenciamento de portas, host e TLS. Ele é conectado diretamente a um virtual service que será responsável pelo roteamento. É isso mesmo, galera. Então, como ele fica ali nos layers 4 a 6, o que acontece? Ele vai ser responsável por o dado cru que vai estar chegando, como ele vai se comunicar, toda aquela parte de transporte, mas não vai ser ele que vai processar essa informação. Legal? Então, essa que é a nossa ideia de quando a gente está falando de Gateway. Lembrando, a gente tem o Ingress Gateway e o Ingress Gateway aí no Istio. Legal? O outro camarada que a gente falou também é o nosso virtual service. O que é o nosso virtual service? Um virtual service permite você configurar as requisições, como as requisições serão roteadas para um serviço. Ela possui uma série de regras que, quando aplicadas, farão com que a requisição seja direcionada ao destino correto.

**[02:26]** Então, lembre-se pessoal, o virtual service é um roteador. Ele não é o serviço do Kubernetes. É super importante você entender. Quando você está trabalhando com o Istio, você ainda está trabalhando com o serviço do Kubernetes, porque é a partir do serviço que você vai conseguir fazer aquela conexão entre os pods e o serviço. Mas o virtual service, ele aplica uma camada em cima disso, consegue mudar esse processo de comunicação para enviar essas requisições para um destino. Legal? Então, esse é o nosso ponto principal de quando a gente está falando do virtual service. Então, o que ele consegue fazer? Rotear tráfego, ele consegue trabalhar com subsets, ele consegue trabalhar com fault injection, com retries e com timeout. Legal? E aí, finalmente, nós chegamos nas nossas destination rules. São regras de destino.

**[03:25]** Então, o que são as destination rules? Inclusive, eu dei uma traduzida aqui da documentação oficial do site do Istio. Então, vamos lá. Você pode pensar nos virtual services como uma forma que você tem para rotear o tráfego para um destino. Então, você usa as destination rules para configurar o que acontece quando o tráfego chega naquele destino. O que acontece com o tráfego quando ele chega naquele destino. Então, o virtual service manda isso para um destino, as destination rules fazem essas configurações para, então, a requisição chegar no destino final. Maravilha? Então, esses são os principais pilares quando a gente está falando ali em gerenciamento de tráfego com o Istio. Gateway, destination rules e também a virtual service. Tem mais alguns camaradas, mas esses são os principais e eu acho que são com esses caras aí, de forma geral, que você precisa entender. Maravilha?

**[04:34]** Agora, que esses conceitos estão um pouco mais claros e eu acredito, obviamente, que quando a gente colocar a mão na massa, tudo vai ficar mais claro ainda, tá? O nosso ponto agora é que chegou a hora de botar a mão na massa. Beleza? Então, vamos lá para o próximo vídeo, que eu tô louco para colocar a mão na massa e a gente vai fazer bem passo a passo aqui, para que a gente consiga, sim, trabalhar com virtual service, que a gente consiga trabalhar com as nossas destination rules. Maravilha? Então, vamos que vamos!

---

← [Conceitos básicos](../m04-gerenciamento-de-trafego/f306-m04-a02-conceitos-basicos.md) · [Criando versões de deployments](../m04-gerenciamento-de-trafego/f306-m04-a04-criando-versoes-de-deployments.md) →
