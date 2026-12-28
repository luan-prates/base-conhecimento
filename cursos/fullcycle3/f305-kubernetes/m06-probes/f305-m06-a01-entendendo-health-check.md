---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Probes"
aula: 1
titulo: "Entendendo health check"
duracao: "04:45"
status: transcrita
conteudo_id: 6865
video_id: "bc3cbe9c-bb70-4346-8cbc-c94561bd6a76"
temas: []
---

# Entendendo health check

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Probes](f305-m06-probes.md)

← [Secrets e variáveis de ambiente](../m05-objetos-de-configuracao/f305-m05-a05-secrets-e-variaveis-de-ambiente.md) · [Criando endpoint Healthz](../m06-probes/f305-m06-a02-criando-endpoint-healthz.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente chegou numa parte bem interessante aqui quando a gente está falando sobre o Kubernetes, tá? A parada é o seguinte, eu acredito que você já deva ter ouvido falar em Health Check, basicamente é uma forma para você verificar se a sua aplicação está saudável e se essa aplicação estiver saudável, tá tudo bem, mas se ela não estiver a gente tem que tomar alguma ação. O grande problema é que a nossa aplicação e principalmente o ciclo de vida dela são bem distintos e é por conta disso que a gente tem que entender que quando nós estamos trabalhando ali com o Health Check, nós temos que entender os momentos da nossa aplicação, é isso mesmo, a gente tem que entender esses momentos e esses momentos definitivamente eles vão nos ajudar a garantir que nossa aplicação sempre esteja disponível. E nesse ponto você deve estar pensando, Wesley, mas quais momentos que você está falando?

**[01:03]** Vamos lá, se a sua aplicação está funcionando no ar e está tudo bem, está tudo ok funcionando, você precisa de algum mecanismo que fique verificando em tempos em tempos ali na sua aplicação, tá? Se está tudo ok com ela, se ela não estiver, o que nós podemos fazer? No caso do Kubernetes, provavelmente a gente vai reiniciar o nosso container, a gente reinicia aquele processo do container para que a aplicação volte ao normal, isso é uma opção. Por outro lado, existe um outro fator, o fator de quando nós estamos subindo a nossa aplicação ali pela primeira vez, como que eu sei se ela está pronta para ir para a produção? Vamos dar um exemplo, eu estou subindo um banco de dados e às vezes o banco de dados ele demora 10 segundos para iniciar, correto? 10, 20, 30, não interessa. Nesse momento que esse banco de dados ele está iniciando, eu não quero jogar tráfego para esse cara, porque provavelmente quem mandar e quem cair nesse pódio, o que vai acontecer no final das contas, simplesmente vai se dar conta de um erro.

**[02:17]** Então, o que acontece? Nós temos que garantir que na hora que a gente está subindo a nossa aplicação, a gente só vai mandar tráfego quando a nossa aplicação estiver pronta. Então perceba, a gente já tem dois pontos, dois momentos importantes quando a gente está trabalhando, quando a aplicação está no ar e quando a aplicação ainda está sendo inicializada. Agora, a gente tem um outro ponto, vamos imaginar que a aplicação está no ar, está tudo funcionando e essa aplicação dê problema. Obviamente que a gente pode reiniciar o processo, mas às vezes, antes mesmo de reiniciar o processo, a primeira coisa que eu tenho que fazer é fazer com que o tráfego não seja mais enviado para aquele determinado pódio, porque senão o pessoal vai continuar tendo um erro. É mesmo aquela história, eu sei que está com problema, por que eu vou continuar mandando o tráfego para aquele local? Então, nesse momento eu tenho que parar de mandar, de enviar tráfego e reiniciar o meu container. Então, se você perceber, existem determinadas situações que você queira garantir que a sua aplicação esteja funcionando bonitinha. E é exatamente isso que a gente vai falar.

**[03:36]** Nós vamos falar sobre liveness probe, nós vamos falar sobre readiness probe e nós vamos também falar sobre startup probe. Então, isso é um assunto extremamente importante e eu vou ser bem honesto com você, eu já caí em algumas filadas para trabalhar com esses recursos e eu vou tentar explicar essas filadas para você, para evitar que você cometa os mesmos erros, porque afinal de contas, quando a gente começa a misturar esses fatores, você pode encontrar algumas situações que talvez você não tenha pensado nisso antes e que vai ser bem nociva para a sua aplicação. Maravilha? Então, o que nós vamos fazer agora? Nós simplesmente vamos mandar pau e botar para rolar os nossos exemplos utilizando a probes aqui para a gente, liveness startup e readiness. Maravilha?

**[04:38]** Então, vamos lá meu povo!

---

← [Secrets e variáveis de ambiente](../m05-objetos-de-configuracao/f305-m05-a05-secrets-e-variaveis-de-ambiente.md) · [Criando endpoint Healthz](../m06-probes/f305-m06-a02-criando-endpoint-healthz.md) →
