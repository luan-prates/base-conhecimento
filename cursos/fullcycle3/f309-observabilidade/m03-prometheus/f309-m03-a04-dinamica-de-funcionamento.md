---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 4
titulo: "Dinâmica de funcionamento"
duracao: "03:44"
status: transcrita
conteudo_id: 7154
video_id: "7ab922e9-0be5-4592-ad50-81e07528192f"
temas: []
---

# Dinâmica de funcionamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Conceitos iniciais](../m03-prometheus/f309-m03-a03-conceitos-iniciais.md) · [Prometheus vs pull](../m03-prometheus/f309-m03-a05-prometheus-vs-pull.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente começou a falar um pouquinho sobre a história do Prometheus, as principais aplicabilidades que ele vai ter. Mas vamos entender agora um pouco mais sobre os conceitos iniciais, sobre essa tecnologia, principalmente para a gente conseguir diferenciar como que ele trabalha um pouquinho, vamos dizer, diferente de, por exemplo, a própria Elastic Stack. Então vamos lá, vamos aí para esses conceitos iniciais. Seguinte, meu povo, vamos imaginar que eu tenho uma aplicação, aí eu tenho um serviço que faz um monitoramento, por exemplo, e aí o que acontece? Eu tenho um agente, aí o que acontece? De tempo em tempo a gente vai enviando as informações para o nosso serviço monitor de forma ativa. Eu não sei se você conseguiu se ligar, mas isso lembra muito como a própria Elastic Stack funciona. Por exemplo, o Filebit, o Heartbit, o Masterbit, ele trabalha exatamente dessa forma.

**[01:15]** Você tem a sua aplicação rodando, o seu servidor rodando, você instala esses caras que são, no final das contas, agentes e eles ficam enviando as informações ali, por exemplo, para o Elasticsearch da vida. Porém, a gente tem uma outra forma aqui. Eu tenho minha aplicação, eu tenho um serviço monitor e eu tenho uma outra forma. Ao invés de eu instalar um agente na minha aplicação, eu faço com que o próprio serviço monitor, de tempos em tempos, vá até a aplicação e fique pegando as informações. Então, basicamente, o que acontece? Uma vez que ele pega a informação, a aplicação volta, essa informação volta e é gravada no serviço monitor.

**[02:06]** Então, se você olhar bem, a gente tem algo onde a gente pega as informações, as métricas, etc, de forma ativa, onde a aplicação tem que mandar essa parada para a gente e a gente tem a forma passiva, onde a aplicação não tem que fazer nada e o próprio serviço monitor consegue pegar as informações para a gente. Então, se você for olhar, a primeira opção que a gente tem ali é a própria Elasticsec. A gente consegue pegar as informações através dos agentes e mandar. E a outra opção que a gente tem aqui é o Prometheus. O Prometheus trabalha de forma diferente, por exemplo, da Elasticsec.

**[02:54]** O que o Prometheus faz? Ele vai até a aplicação, de tempos em tempos, e vai pegando e coletando as informações. Então, o que é importante para o nosso caso é que a aplicação em si se mantenha, vamos dizer, online e que consiga disponibilizar para a gente um endpoint para que o serviço consiga chegar até lá e pegar as métricas que a gente precisa. Então, essa que é a ideia de como funciona os principais conceitos quando a gente está trabalhando com o Prometheus. Maravilha? Então, esse é o primeiro passo que você tem que entender da dinâmica de funcionamento desse carro.

---

← [Conceitos iniciais](../m03-prometheus/f309-m03-a03-conceitos-iniciais.md) · [Prometheus vs pull](../m03-prometheus/f309-m03-a05-prometheus-vs-pull.md) →
