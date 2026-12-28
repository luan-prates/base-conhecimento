---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Probes"
aula: 6
titulo: "Trabalhando com startupProbe"
duracao: "06:55"
status: transcrita
conteudo_id: 6941
video_id: "03bd486c-9a97-4f1a-892b-9f6acbad34cc"
temas: []
---

# Trabalhando com startupProbe

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Probes](f305-m06-probes.md)

← [Combinando Liveness e Readiness](../m06-probes/f305-m06-a05-combinando-liveness-e-readiness.md) · [Instalando metrics-server](../m07-resources-e-hpa/f305-m07-a01-instalando-metrics-server.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior, o que que a gente fez? A gente combinou o liveness e o readiness, mas você deve ter percebido que tem toda aquela maracutaia. Mas e se eu tivesse uma forma de evitar esse problema? E é por conta disso que a partir da versão 1.16 do Kubernetes, eles adicionaram um outro camarada que nos ajuda com essa tarefa. Esse cara aqui, ele é chamado de startup probe. O que que esse cara aqui faz no final das contas? Esse cara, ele funciona como se fosse o readiness, mas somente no processo de inicialização. Deixa eu colocar aqui, startup probe. O que que esse cara faz no final das contas? Ele fica fazendo a verificação, até ele ficar pronto. Quando fica o pronto, aí sim o readiness e o liveness, eles começam a contar.

**[00:55]** Então eu não tenho mais aquele problema inicial de que se o liveness começar a reiniciar o processo, enquanto eu tiver o problema com o readiness, não. Esse cara garante a inicialização inicial e depois esses caras trabalham em conjunto e a gente evita aquele problema. Como que funciona Wesley? Nesse caso, você tem que tomar cuidado apenas com uma coisa. O que que acontece? Esse cara, ele vai desde o início, você pode colocar um initial delay aqui pra ele, mas vamos imaginar que eu vou tirar esse cara aqui e ele não vai esperar nada. É um segundo que ele vai esperar para ele começar a rodar. O que que vai acontecer? Você percebe que aqui, a cada três segundos, ele vai tentar fazer o processo. A cada três segundos ele vai fazer a verificação. E o failure threshold está 1. Então nesse caso ele vai tentar uma vez e depois o startup ele vai parar.

**[01:49]** Daí o nosso container nunca vai ficar pronto. Então é aqui que a grande sacada, aqui que mora a grande sacada. Vamos imaginar que eu coloque esse cara aqui, 10. Então significa que a cada três segundos ele vai tentar durante dez vezes. Então 3 vezes 10 é 30. Então significa que ele vai tentar pelo menos por 30 segundos. Legal? Então isso aqui é um ponto. Agora vamos imaginar aqui que eu quero colocar 30 aqui. 30 vezes 30 dá 90. Então aqui eu vou ter um minuto e meio. Então vamos imaginar que eu quero que por um minuto e meio ele tente verificar se a minha aplicação está no ar. Se a minha aplicação ficar no ar até um minuto e meio, o que que vai acontecer? Aí ele libera e o readiness e o liveness eles começam a valer aqui pra gente. E isso que é o mais interessante galera.

**[02:54]** Por quê? Porque se a minha aplicação demora, sei lá, até dois minutos para funcionar ou até um minuto e meio para funcionar, o que que vai acontecer? Esse cara verifica desde o minuto inicial. Tá pronto? Não. Tá pronto? Não. Tá pronto? Ele já libera. E o limite máximo você que acaba estipulando. Então eu falo, olha, pode falhar 30 vezes no período de 30 segundos. Ou seja, vai dar pelo menos 90 segundos de falha. Então se até 90 segundos não for no ar, aí beleza. O container não sobe mesmo porque deve ter algum problema grave. Caso contrário, ele já libera pro readiness e também pro liveness. Nesse caso aqui, eu inclusive até tiro esse initial delay seconds. Por quê? Porque esse cara aqui já verificou pra mim se a minha aplicação está pronta pra rodar. Show? Vamos ver como é que essa parada funciona. Eu vou dar aqui rodar. Ele vai começar a rodar o meu container e o startup ele vai começar a fazer essa verificação que eu estava querendo. Vamos lá. Vamos aguardar mais um momentinho. Ficou pronto. Ok? E agora a minha aplicação está de boas, funcionando certinho e provavelmente a gente só vai ter aquele problema agora quando passar dos 30 segundos que não vai ficar mais pronto por causa do readiness e o liveness vai reiniciar o meu container. Não está mais pronto e o liveness reiniciou. Agora, novamente, a gente vai ter o startup novamente. Startup está rodando lá, até 90 segundos ele vai verificar. A aplicação ficou pronta? Ok.

**[04:36]** E está aqui funcionando pra gente novamente. A gente vai ficar sempre nesse loop porque quando der 30 segundos vai dar problema, o readiness tira isso do tráfego, o liveness reinicia o container, o startup verifica se está pronto para iniciar o processo. Quando tiver, ele libera o tráfego novamente aqui pra gente. Então vai ficar aí assim eternamente por causa da nossa aplicação. Galera, eu acho que essa é uma das partes que poucas pessoas acabam olhando a fundo e acabam fazendo uma lambança na hora que você for trabalhar com o Kubernetes. Agora que você entende a diferença entre startup probe, readiness probe e liveness probe, eu acredito que você consegue olhar para a sua aplicação caso a caso e ver qual é a melhor forma pra você botar tudo isso no ar. De qualquer forma, eu sempre, sempre recomendo você usar o startup probe porque esse cara é o cara que vai falar a partir de quando o liveness e o readiness vão poder ser utilizado aqui com a gente. Maravilha? Pessoal, uma dica, eu sei que você está fazendo um curso e tudo mais, curso é pra aprender, mas não deixe de visitar a documentação do site do Kubernetes, ela é muito boa, tem muitos detalhes. Esses detalhes acabam não explicando meio que dessa forma que eu mostrei, acaba não falando dessas pegadinhas, mas tem todos os parâmetros, tem os valores default e tudo mais.

**[06:19]** Maravilha? Espero que você realmente tenha gostado aqui desse capítulo, porque realmente é importante para garantir que a sua aplicação esteja funcionando, esteja saudável e que você possa ter paz de espírito, inclusive saber se algo deu problema, ele pode ser reiniciado e se alguma coisa está com problema, aquele pode não vai receber tráfego enquanto a situação não estiver tudo ok. Maravilha? Um grande abraço pra você, tudo de bom e vamos que vamos!

---

← [Combinando Liveness e Readiness](../m06-probes/f305-m06-a05-combinando-liveness-e-readiness.md) · [Instalando metrics-server](../m07-resources-e-hpa/f305-m07-a01-instalando-metrics-server.md) →
