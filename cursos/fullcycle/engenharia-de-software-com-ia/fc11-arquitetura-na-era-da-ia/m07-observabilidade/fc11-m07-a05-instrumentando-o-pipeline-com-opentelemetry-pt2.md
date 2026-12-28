---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 5
titulo: "Instrumentando o pipeline com OpenTelemetry - PT2"
duracao: "04:12"
status: transcrita
conteudo_id: 18752
video_id: "d93ed279-31d8-4195-b2b8-252f1e95aad4"
temas: []
---

# Instrumentando o pipeline com OpenTelemetry - PT2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Instrumentando o pipeline com OpenTelemetry](../m07-observabilidade/fc11-m07-a04-instrumentando-o-pipeline-com-opentelemetry.md) · [OTEL - Show me the code](../m07-observabilidade/fc11-m07-a06-otel-show-me-the-code.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente viu os tracings aparecendo, mas olha só que interessante, tá? Eu já vou forçando aqui com variável de ambiente que fica ficando até mais fácil de a gente visualizar. Eu vou mandar aqui que observability está enabled, os traces exporter está como console, para aparecer no console, mas eu estou colocando aqui o no re-rank para ele não fazer a etapa de re-ranking, tá? E agora, o que acontece no meio da história? Quando eu faço aquela minha pergunta, aqui, qual é a SLA, o que vai acontecer? Ele vai trazer tudo aquilo que eu já tinha colocado ali para a gente. Porém, se você olhar, você não vai ver mais o re-rank aqui. Por quê?

**[00:48]** Porque ele pulou essa etapa e uma vez na hora que ele pula essa etapa, simplesmente isso não vai ser, porque acabou não passando por isso. Então, esse aí é um ponto. Por outro lado, deixa eu dar um CTRL C aqui, eu posso, nesse caso, passar, por exemplo, uma mensagem colocando, por exemplo, o token da OpenAI errado. E aí, nesse caso, o que acontece no final das contas quando eu vou trabalhar dessa forma? Deixa eu dar um enter aqui para a gente. Então, eu tenho o meu chat totalmente normal aqui para mim. Mas o que acontece?

**[01:35]** Eu vou botar aquela minha pergunta base. E a gente sabe que a gente está com o token da OpenAI errado. E agora, espera um pouquinho. O que ele está dando aqui? Vamos lá. Vamos lá. Chat started. Qual é o plano da OpenAI? Ele está falando que está inválido. Espera um pouquinho, que eu acho que é por conta do espaçamento. Espera aí. Aqui, observability. Ah não, está certo mesmo. Acho que é isso mesmo. Aqui. Vamos lá. Eu quero mostrar para vocês o seguinte erro, o seguinte problema. Olha aqui. Quando ele cai no reg do pipeline em si, o que vai acontecer? Você vai ver que eu tive aqui como status, error.

**[02:25]** e a descrição que eu tive um problema de autenticação. E depois tudo deu errado, porque a minha aplicação não está tratando bonitinho lá, olha, se a OpenAI estiver errada, dá uma resposta bonita para o usuário. Mas o ponto aqui que eu queria mostrar para vocês é que quando nós temos uma etapa ali com um problema, você vai perceber que isso aqui acaba se expandindo no meio da história, porque ele precisou do query planning para fazer o planejamento, eu tive um erro de API. para tentar fazer o Pipeline Reg rodar, que é o guarda-chuva principal, o que acontece? Ele teve erro de autenticação ali também. Então, aqui a gente consegue, de forma geral, mostrar que o quê? Que quando você também tem problemas, você também acaba tendo esse tipo de informação, porque você consegue acabar trabalhando.

**[03:20]** Agora... Uma coisa que é interessante é que se eu trabalhar com erro, É importante que os meus erros estejam ali trabalhando tudo certinho. O único ponto que nós temos que perceber no meio de tudo isso é que nós temos que ser intencionais para que a gente consiga adaptar a utilização dessas bibliotecas dentro da nossa aplicação com o que a gente quer. Ou seja, cada etapa da minha aplicação tem que ser importante e intencionalmente marcada como um span, como uma fatia que eu quero observar. Às vezes você não quer observar de uma forma tão granular, então você não precisa ficar criando um span para cada pedacinho do seu software. Mas às vezes faz muito sentido e nesse ponto é importante saber o que você vai querer medir. Fechou?

---

← [Instrumentando o pipeline com OpenTelemetry](../m07-observabilidade/fc11-m07-a04-instrumentando-o-pipeline-com-opentelemetry.md) · [OTEL - Show me the code](../m07-observabilidade/fc11-m07-a06-otel-show-me-the-code.md) →
