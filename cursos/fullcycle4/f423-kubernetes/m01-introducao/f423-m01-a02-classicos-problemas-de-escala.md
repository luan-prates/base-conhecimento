---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Introdução"
aula: 2
titulo: "Clássicos problemas de escala"
duracao: "08:15"
status: transcrita
conteudo_id: 17725
video_id: "b21b7cbc-f539-468c-9469-2b0877c434f5"
temas: []
---

# Clássicos problemas de escala

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Introdução](f423-m01-introducao.md)

← [Boas Vindas ao Kubernetes](../m01-introducao/f423-m01-a01-boas-vindas-ao-kubernetes.md) · [Problemas que o Kubernetes resolve](../m01-introducao/f423-m01-a03-problemas-que-o-kubernetes-resolve.md) →

## Transcrição

**[00:00]** Esse curso aqui eu pretendo fazer de forma bem prática, ou seja, mostrando um pouco como você vai, de forma real, utilizar o Kubernetes para resolver problemas que existem no cotidiano de qualquer empresa que cresce. Porque uma coisa é você ter uma aplicação, que ela é pequenininha, você ter simplesmente um servidor ali que roda essa aplicação e atende e está tudo bem. Mas, quando esse projeto ganha popularidade, então... Com isso vêm também os problemas. No caso, os problemas de escala. Então, quando você tem muitos acessos. Então, tudo isso implica em alguns problemas que o Kubernetes vem justamente para resolver. Não quer dizer que ele é a solução definitiva para resolver todos os casos. Mas, quando o assunto é escala, ele resolve muito bem. Não só escala, mas também organização.

**[00:49]** Porque o Kubernetes, além de ter as próprias ferramentas, você pode trabalhar com várias outras ferramentas. Para ter todo um fluxo de desenvolvimento realmente completo. Ou seja, você pode ter ferramentas de pipeline ligadas a ele, justamente para ter um processo de CI. Ele tem um processo de CD também, de entrega dessa aplicação, que a gente vai falar mais. Mas você também pode utilizar ferramentas muito populares que ajudam ainda mais nesse processo, como por exemplo o Argo. O Argo ajuda muito para você ter uma parte visual de toda a entrega da sua aplicação. Enfim. Eu vou trazer aqui um cenário bem resumido de um problema real que pode ter e como que o Kubernetes pode te ajudar a resolver. Então pensa aqui comigo. Estou nessa ferramenta, vou desenhar aqui mais ou menos uma máquina.

**[01:38]** Então a gente tem uma aplicação que roda, por exemplo, aqui em uma máquina. Certo? Deixa eu desenhar aqui. Beleza. Então a gente tem uma máquina. E essa máquina hoje, essa aplicação, ela roda, por exemplo, com, vamos supor, que 8... de memória, 8 GB de memória, e, por exemplo, dois núcleos de CPU. Ok, para mim não importa onde essa aplicação roda, seja na GCP, na AWS, na DigitalOcean, tanto faz, ou na OCI, na Azure, não importa. Essa aplicação hoje atende e, por algum motivo, está rodando tudo bem. Mas, começou a receber mais tráfego. Então, o que você normalmente faz? Muitos times fazem isso. Vai lá, simplesmente, e coloca mais recurso computacional nessa máquina.

**[02:45]** Então, com isso, você tem uma escala vertical. Para isso, eu tenho que desligar essa máquina, colocar mais recurso nela, isso corre risco de perder a máquina, de corromper o disco, enfim. Então, você tem uma implicação de vários problemas aqui. Então, a gente tem a escala vertical. Isso que vai atender. Mas, pensa o seguinte, em muitos projetos, é muito comum você ter ali um período sazonal. Por exemplo, das 8 da manhã até as 18 horas. Você tem esse período onde recebe muito tráfego, mas, por exemplo, à noite não tem muito tráfego. Então se eu fiz essa escala dessa máquina, ou seja, por algum motivo eu vim aqui para você colocar mais 6 CPU e 24 de memória, por exemplo, para atender esse pico que eu tenho nesse período sazonal, que é no período do dia a dia. Se eu fiz isso, à noite esse recurso vai continuar rodando aqui.

**[03:32]** Então eu vou estar pagando por aquilo que eu não utilizo. Logo, essa máquina vai ficar ociosa. Eu até posso fazer o downgrade dela à noite, acontece isso em ambiente homolog, é comum esse cenário, mas pensa que toda vez tem que fazer o upgrade, tem que fazer o downgrade, tem um período onde essa aplicação fica indisponível por conta desse upgrade e downgrade, em um sistema crítico isso é extremamente inviável, e o ponto é, o Kubernetes resolve de forma muito prática isso daqui. Por quê? Vou dar um exemplo aqui. Imagina que dentro dessa máquina, pensando no cenário legal, a gente tem apenas uma... única aplicação rodando aqui dentro. Então vamos chamar aqui de aplicação A. Então essa aplicação A, ela roda aqui dentro dessa máquina, certo? Beleza.

**[04:20]** Então é um cenário comum. Existem muitas empresas que trabalham dessa forma, os projetos trabalham dessa forma, fazendo o upgrade e o degrade manual dessa máquina. Qual que é o ponto do Kubernetes? Como que de forma prática ele resolve? A gente não vai ter uma única aplicação rodando. eu vou ter um ambiente controlado pelo Kubernetes, onde eu vou ter várias máquinas, não precisa ser máquinas deste tamanho aqui. Então, em vez de ter uma máquina com essa capacidade toda, eu posso ter várias mini máquinas ou máquinas menores. Aí depende muito de como você quer gerenciar. Então, imagina aqui. Então, eu vou ter uma máquina aqui que a gente chama de Node. Então, eu vou ter um Node A, vou ter um Node B, vou ter um Node C.

**[05:13]** Lembrando que isso aqui é apenas um... uma demonstração bem resumida do que o Kubernetes faz. Então, em vez de ter uma única máquina, eu vou ter três máquinas que a gente nomeia aqui de node, e o Kubernetes vai gerenciar essa aplicação dentro desses nodes. Então, essa aplicaçãozinha aqui, ela não vai rodar, não vou ter apenas uma única dessa aplicação, vou ter várias dela. Então, vou ter várias cópias dessa aplicação, que vai estar em um container, então vai ser um container, no final do dia, o Kubernetes ela orquestra containers, Então ele vai orquestrar isso de forma automática e essas aplicações rodar tudo dentro dessas máquinas, desses nodes, de forma distribuída.

**[06:02]** Então o Kubernetes vai definir até como que você, até como não que você, você não precisa se preocupar com isso, até como que ele gerencia as cópias dessas aplicações dentro dos nodes. E qual que é a vantagem? Tudo aqui é feito para, por exemplo, cair. Então se eventualmente essa máquina aqui cai, por exemplo, se essa máquina cai, é indisponibilidade total do teu sistema. Porém, nesse cenário aqui, se esse carinha cai, o próprio Kubernetes cria um novo node para substituir aquele. E como essa aplicação tem várias cópias em outros nodes, ou seja, em outras máquinas, logo você não tem perda, você não tem downtime. A não ser que seja um fluxo muito grande, mas aí você roda também com sobras. Tudo isso tem como a gente configurar, declarar. Então você roda com sobras. Então todo o tráfego que até então estava chegando aqui, distribuído nesses três nodes, que o próprio Kubernetes consegue gerenciar tudo isso aí.

**[06:56]** Então o próprio tráfego está chegando nesses três nodes. Agora ele vai mandar para apenas dois nodes que estão disponíveis e vai subir um outro node para substituir aqui. Então é assim que ele funciona de forma muito resumida. Isso aqui é apenas um contexto de como ele funciona. Obviamente tem conceitos muito mais complexos que a gente vai vendo ao longo do nosso treinamento aqui para ficar mais claro. Mas perceba, só de entender isso aqui você já sabe que ele resolve, além de resolver esse problema da escala vertical, ele resolve também esse ponto que a gente coloca mais nodes aqui. Então se eu preciso de mais tráfego, ele vai colocar automaticamente mais nodes para entender aquele pico de tráfego. E conforme o tráfego vai diminuindo, ele vai removendo os nodes de forma que eu pago apenas...

**[07:41]** bem configurado, obviamente, eu vou utilizar apenas aquilo que eu realmente preciso. Então, se no meu pico eu preciso de vários nodes, beleza, coloca vários nodes, mas se à noite eu não preciso, ele remove isso automático. Então, num ambiente muito grande, ele resolve muito bem esse problema de escala onde você vai pagar por apenas aquilo que utiliza, porque a gente sabe que esses recursos aqui, CPU, especialmente memória, especialmente CPU, são extremamente caros. Então é isso aí e bora continuar.

---

← [Boas Vindas ao Kubernetes](../m01-introducao/f423-m01-a01-boas-vindas-ao-kubernetes.md) · [Problemas que o Kubernetes resolve](../m01-introducao/f423-m01-a03-problemas-que-o-kubernetes-resolve.md) →
