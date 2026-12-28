---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Probes"
aula: 2
titulo: "Criando endpoint Healthz"
duracao: "08:53"
status: transcrita
conteudo_id: 6866
video_id: "8d4031ab-ec3f-4e08-9557-768894440233"
temas: []
---

# Criando endpoint Healthz

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Probes](f305-m06-probes.md)

← [Entendendo health check](../m06-probes/f305-m06-a01-entendendo-health-check.md) · [Liveness na prática](../m06-probes/f305-m06-a03-liveness-na-pratica.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a colocar a mão na massa e brincar com essas situações aqui pra você entender um pouco melhor sobre tudo aquilo que eu acabei de falar. Maravilha? E pra isso nós precisamos fazer algumas brincadeiras aqui pra gente conseguir simular esses tipos de problema. Então eu vou fazer o seguinte, eu vou fechar esse secret, esse config map, e a gente vai voltar a mexer nesse server.go. Como que a gente vai fazer esse server.go? Primeiramente, o que eu vou fazer? Eu vou criar uma variável aqui, tá? Eu vou criar uma variável chamada startedAt, e eu vou falar que essa variável ela é um time.now, porque com isso a gente pega o momento que o nosso programa começou a ser inicializado. Também eu vou gerar um endpoint aqui pra mim chamado de barra.health.z. Normalmente isso aqui é um padrão que normalmente todo mundo utiliza de um endpoint que a gente serve para verificar o status da nossa aplicação, e eu vou colocar aqui, vou criar uma função aqui pra gente. Maravilha? Acredito que está tudo ok. Vou copiar uma função aqui pra gente, e agora a gente vai botar esse.health.z pra gente brincar.

**[01:27]** Vamos ver. Primeira coisa que eu quero fazer aqui com vocês, pra gente brincar, é em relação a garantir que a nossa aplicação está saudável. Então de tempos em tempos eu vou verificar a saúde da nossa aplicação. Como que eu vou fazer isso? Bom, de uma forma bem tosquinha aqui, mas eu acho que vai nos ajudar. Eu vou criar aqui uma variável chamada duration, e eu vou falar que essa variável duration é um time since a gente começou, since we started at. Porque aqui eu vou saber o tempo que eu iniciei, e vou subtrair do tempo que ele vai estar executando esse processo. Então eu vou saber quanto tempo eu estou online nesse momento. Então eu vou pegar esse tempo, subtrair, e eu vou saber quanto tempo realmente eu estou olhando. E agora eu vou fazer o seguinte.

**[02:25]** Olha só que interessante. Eu vou fazer if duration.seconds for maior que 25, ou seja, maior que 25 segundos, ou seja, quando passar 25 segundos que a minha aplicação está no ar, o que eu vou fazer? Eu vou mandar pra ela um header 500, ou seja, eu vou retornar pra ela aqui um erro 500. E aqui, opa, um erro 500, e aqui, o que eu vou fazer? Basicamente eu vou falar o seguinte, deixa eu colocar, vai ficar melhor, colocar fmt.sprintf, e eu vou falar o seguinte, duration dois pontos, e eu vou colocar o tempo da nossa duração aqui, que é duration.seconds. Maravilha? E aqui é o right header, né?

**[03:33]** Fazendo besteira. Right header. Show de bola. Então, se nós tivermos um probleminha aqui com o erro nosso, depois de 25 segundos, a gente vai dar um erro 500. Caso contrário, o que nós vamos fazer? O right header, código 200, o right, e agora aqui eu vou retornar um ok. Maravilha? Então, quando a gente acessar a nossa aplicação, tudo vai estar funcionando perfeito, porque ele vai sempre retornar ok, mas depois de 25 segundos, nós vamos receber um erro e a nossa aplicação vai começar a engasgar. Beleza? Então, essa aqui é a nossa ideia. Como que eu vou fazer? Qual a versão que nós estamos aqui do nosso negócio? 5.2, eu vou gerar um build aqui com a 5.3 para a gente, tá? Build, deixa eu colocar aqui 5.3, vamos lá. 5.3, vou gerar esse build aqui.

**[04:42]** Show de bola. E agora eu vou dar um push aqui também. 5.3 e ele vai subir essa versão aqui, lá para o nosso container register. Show de bola? Agora, significa que quando a gente colocar a nossa aplicação no ar, em tese, vai estar tudo ok. Legal? Então, o que eu vou fazer aqui? Eu vou dar um apply, e olha só, deixa eu mostrar aqui para vocês o que eu fiz na realidade. Deixa eu dar um delete deploy e eu vou dar um kubectl apply-f k8s deployment. Depois eu vou ver os meus pods rodando aqui.

**[05:30]** Então, a gente está criando o nosso container, nosso container está funcionando agora aqui para a gente, tudo bonitinho, e a nossa aplicação, como qualquer outra, está lá funcionando. Ela tem um age aqui dela, 18 segundos, mas o que acontece? A partir dos 28 segundos, nos 25 segundos, a nossa aplicação vai dar um problema, mas você vai perceber que ela está rodando ainda e está tudo funcionando por aqui. Por quê? Porque a nossa aplicação, o Kubernetes, ele não sabe que nós estamos com problema. Wesley, como que eu posso saber disso aqui? Eu posso dar um port forward e vamos tentar acessar o nosso serviço aqui.

**[06:19]** Então, vamos lá, localhost 2.9000 barra health. Opa, deixa eu pegar aqui. Vi ter errado, era health. Está faltando um L. Ô Jesus, como que eu... health z. Vamos lá, o que está rolando? Por que ele não está pegando esse meu endpoint aqui? Será que eu coloquei uma parada errada? health z. A tese era para estar rolando. Vamos lá, espera um pouquinho. Será que eu não coloquei a versão correta? Ah, eu não mudei aqui, né? É 5.3. Aí não ia funcionar mesmo, né, doutor Wesley? Então, eu vou dar um apply, vou subir meu pod novamente, ubctl get ipo. Está rodando já o meu pod. Eu vou dar um import forward e vou acessar o endereço. Vamos lá. Está ok até agora. Então, a minha aplicação está funcionando.

**[07:36]** Vamos imaginar que aqui a gente está verificando se está tudo no ar, se está tudo ok. E está tudo funcionando a minha aplicação. Mas daqui a pouquinho, quando passar 25 segundos, eu vou pegar esse erro. Então, aqui a partir desse momento, já erro 500 e a nossa aplicação não está legal. A nossa aplicação definitivamente não está saudável e aqui nesse momento era para a gente tomar alguma medida. Mas o Kubernetes não sabe que essa aplicação não está saudável e é por conta disso que nós vamos trabalhar com um camarada chamado de liveness pro. O que é o famoso liveness pro? Esse cara aí, ele vai verificar, verificando de tempos em tempos, se a nossa aplicação está saudável para evitar o que está acontecendo agora. A gente tem um problema, tem um endpoint que a gente consegue verificar esse problema, mas ainda assim o Kubernetes não sabe dessa existência. Então, para ele, o que ele está fazendo é, o container está rodando, então deixa funcionar. Então é isso que ele está fazendo. No próximo vídeo a gente vai implementar esse camarada e eu tenho certeza que você vai gostar. Vamos lá!

---

← [Entendendo health check](../m06-probes/f305-m06-a01-entendendo-health-check.md) · [Liveness na prática](../m06-probes/f305-m06-a03-liveness-na-pratica.md) →
