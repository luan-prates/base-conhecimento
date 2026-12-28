---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 18
titulo: "Reconfigurando virtual service"
duracao: "07:04"
status: transcrita
conteudo_id: 7078
video_id: "aacb87fc-bea8-428f-b7cf-5b884e16d3c9"
temas: []
---

# Reconfigurando virtual service

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Configurando ingress gateway](../m04-gerenciamento-de-trafego/f306-m04-a17-configurando-ingress-gateway.md) · [Trabalhando com prefixos](../m04-gerenciamento-de-trafego/f306-m04-a19-trabalhando-com-prefixos.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente finalmente conseguiu fazer a configuração do nosso gateway. Então o que isso significa na prática para a gente? Significa agora que todo mundo que quiser acessar o nosso cluster Kubernetes vai conseguir através de determinada porta, mas o mais importante que isso, na hora que eles conseguirem entrar ali no nosso cluster a gente vai ter uma grande surpresa, porque a entrada pelo ingress gateway vai fazer com que essa requisição bata no nosso proxy. Uma vez que ela bata no nosso proxy, a gente vai conseguir rastrear tudo isso e as regras que a gente trabalha com isso também vão ser aplicadas.

**[00:46]** O grande ponto de tudo isso é que a gente conseguiu bater e entrar no nosso proxy. Nosso proxy não, no nosso sistema através do ingress, mas a gente está recebendo aqui um erro 404, que está tudo ok nesse momento. Por quê? Porque uma vez que a gente entrou no nosso ingress, a gente não sabe para onde mandar o tráfego. O ingress, nesse nosso caso, ele só permite a entrada da requisição. Ele não faz tratamento de URL, ele não faz tratamento de absolutamente nada. Ele só vai pegar essa requisição e, adivinha só, ele vai mandar essa requisição para um determinado virtual service. Então, essa é a nossa tarefa que nós precisamos fazer agora. A gente precisa vincular, vamos dizer assim, o nosso ingress gateway com o nosso virtual service, assim toda a requisição que bater no nosso ingress gateway, ela vai automaticamente ser direcionada pelo nosso virtual service e o nosso virtual service vai fazer todo o roteamento para a gente. Maravilha! Então, vamos colocar aqui a mão na massa para a gente botar essa parada para funcionar.

**[02:05]** Então, vamos lá. A primeira coisa que a gente tem que se ligar aqui é que nós estamos trabalhando aqui com o nosso ingress gateway. Então, a gente tem aqui ingress gateway, K3S, a gente poderia chamar com o nome que a gente quisesse. Estava com FIIA, eu mudei aqui para K3S, mas isso aí para a gente é tanto faz no final das contas, porque o mais importante de tudo é que esse ingress gateway é o cara que permite a entrada. E aqui nós temos o nosso virtual service. Mas, se você perceber aqui no nosso virtual service, é o seguinte, qual é a relação desse virtual service com esse ingress gateway? Até o momento nenhum. Mas, a primeira coisa que a gente vai fazer, no nosso ingress gateway, eu estou falando que os hosts podem ser qualquer host.

**[03:00]** Obviamente que eu poderia chegar em algum momento e colocar aqui o meu site .com.br ou poderia colocar até assim, asterisco.meu site, mas nesse momento está aqui pra gente, asterisco. Então, o que eu vou fazer? Aqui no meu virtual service, onde eu tenho os meus queridos hosts também, adivinha o que eu vou fazer? Eu também vou colocar um asterisco aqui na frente. Vamos lá. Por quê? Porque eu entro aqui, bato nesse asterisco e ele fala, opa é asterisco, então esse host asterisco serve. Então, em tese, esses dois nomes aqui têm que ser iguais para o virtual service e o ingress gateway saber que eles estão dando um match. Mas, não apenas isso, meu povo. Por que eu estou dizendo? Porque também no nosso virtual service, a gente vai ter que vincular especificamente, explicitamente, qual o ingress gateway que ele vai ficar observando.

**[04:02]** Então, nesse nosso caso, eu vou colocar o seguinte, após aqui a parte do host, eu vou colocar aqui algo chamado de gateway. Então, vamos lá, gateway e aqui dentro de gateway, eu vou colocar o nome do meu ingress gateway. Nesse caso, é esse nome aqui. Vamos lá, coloquei aqui. Então, nesse momento, agora a coisa está diferente. Eu vou cair no ingress gateway e eu vou cair nesse cara, porque está asterisco. Ele ia pegar aqui, de acordo com os hosts que acessasse. Aí, quando ele acessar, o que vai acontecer? Esse virtual service vai ficar verificando e vai falar o seguinte, opa alguém entrou aqui por qualquer host? Entrou. Entrou por aquele ingress gateway?

**[04:47]** Entrou. Então, cai aqui a requisição. Esse que é o nosso grande ponto. E uma vez que a requisição cai aqui, ele vai seguir para frente essas nossas regras. Então, eu vou dar um kubectl, apply-f, gateway aqui para a gente. A gente vai aplicar. Deixa eu só lembrar se eu salvei. Acho que eu salvei. Aplicou agora aqui a nossa configuração e agora que essa configuração aplicou, todas as vezes que a gente acessar a entrada aqui pelo nosso ingress, ele vai ter que cair por esse camarada aqui. Então, vamos cair aqui. Vou dar um enter. E olha só, full cycle A aqui caiu para mim. E full cycle B, uma hora vai cair no full cycle A e vai ficar alterando o porquê. Porque a gente está seguindo essa nossa regra do virtual service. Se eu chegar agora, Wesley, para de conversinha. Será que é verdade isso?

**[05:45]** Vou colocar um peso aqui 100% e aqui zero. Vou dar um atualizar e agora, em teste, ele só tem que cair no full cycle A. Por que ele vai cair só no full cycle A? Porque ele está passando sim pelo proxy agora. E as regras que a gente está trabalhando, está caindo agora. Que bonitona! Então, olha só que maravilha. Full cycle A. Wesley, está de conversinha? Vou colocar zero aqui, vou colocar 100 aqui, vou atualizar e agora é full cycle B, né? Então, vamos atualizar. Full cycle B aparecendo com a gente. Legal? Pessoal, então com isso, a gente conseguiu vincular um virtual service com o nosso ingress gateway. A gente conseguiu fazer agora, que quando a gente acessa esse cara, ele passa pelo proxy, as regras vão ser aplicadas e, a partir de agora, a gente tem um caminho completo para seguir aqui no Istio, desde o nosso ingresso até a exibição do nosso deployment, de acordo com o virtual service e a destination loop. Maravilha? Então, até isso aí é uma coisa muito bacana que a gente consegue trabalhar com isso. Um grande abraço e até o nosso próximo vídeo.

---

← [Configurando ingress gateway](../m04-gerenciamento-de-trafego/f306-m04-a17-configurando-ingress-gateway.md) · [Trabalhando com prefixos](../m04-gerenciamento-de-trafego/f306-m04-a19-trabalhando-com-prefixos.md) →
