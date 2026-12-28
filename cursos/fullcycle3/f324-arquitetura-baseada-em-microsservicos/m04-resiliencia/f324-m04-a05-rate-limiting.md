---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 5
titulo: "Rate limiting"
duracao: "04:59"
status: transcrita
conteudo_id: 9075
video_id: "697a0991-74a1-4545-8ce3-fce12024eb01"
temas: []
---

# Rate limiting

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Health check](../m04-resiliencia/f324-m04-a04-health-check.md) · [Circuit breaker](../m04-resiliencia/f324-m04-a06-circuit-breaker.md) →

## Transcrição

**[00:00]** Bom pessoal, bora falar agora sobre Rate Limiting. Muita gente provavelmente já ouviu falar sobre Rate Limiting, mas é extremamente importante a gente lembrar tudo isso. O que eu quero que você faça, galera, no final das contas aqui, é que você tenha uma espécie de um Checklist, para você revisar todos os sistemas que você tem, para ver se esses pontos que eu falei aqui sobre resiliência, se eles estão sendo aplicados aí no seu trabalho. Legal? Então vamos falar sobre o Rate Limiting. Rate Limiting, ele consegue proteger o sistema baseado no que ele foi projetado para suportar.

**[00:49]** Lembra que eu falei para você, em relação àquela parte de qualidade? Quando eu projeto um sistema, eu sei quais são os parâmetros que eu consigo garantir qualidade. Acima dessa escala, eu não consigo garantir mais qualidade, então eventualmente eu posso aplicar regras de Rate Limiting. E o que são regras de Rate Limiting? As regras de Rate Limiting, no final das contas, ela consegue limitar a quantidade de requisições que vai chegar naquele sistema. Então quanto mais requisições chegarem, eu consigo barrar de cara, porque se eu receber mais requisições do que eu posso, meu sistema pode capotar, eu perco o meu quesito de qualidade.

**[01:43]** Então o Rate Limiting é algo extremamente importante, não é nenhuma novidade, mas é realmente importante você verificar se você está trabalhando com isso. Legal? Um outro ponto também, e que muitas pessoas acabam deixando passar quando a gente está trabalhando com o Rate Limiting, é em relação a parte de preferências por client. Como assim? Normalmente a gente coloca regras genéricas para conseguir trabalhar com o Rate Limiting. Ou seja, eu falo o seguinte, eu aguento 100 requisições por segundo, mais do que isso eu vou barrar.

**[02:28]** Legal? Mas o que acontece? Você pode imaginar que eu tenho um cliente extremamente importante, é o cliente que mais dá dinheiro para você, e esse cara vai ter que consumir sua API. Esse cara, em tese, ele tem que ter uma super preferência para fazer suas consultas, mas o que acontece? Ele está conseguindo acessar, fazer consultas de somente 10 requisições por segundo, e você tem um cliente que não dá dinheiro, é aquele cara ali que não é estratégico para a sua empresa, e ele está conseguindo fazer 90 requisições por segundo, e daí com 100 requisições por segundo, simplesmente o seu sistema barra todo mundo.

**[03:19]** Você consegue perceber que você está dando preferência, eventualmente, para alguém que não está trazendo dinheiro para a empresa, que não é estratégico, e tirando a oportunidade do cliente que realmente é estratégico para vocês. Então quando você for trabalhar com o Rate Limiting, existem diversas regras, existem diversas formas e sistemas de você conseguir criar grupos de preferências para que o quê? Você pode falar, olha, esse cliente que é estratégico, ele pode fazer 90 requisições por segundo, e o cliente que não é estratégico, ele pode fazer até 10, e aí o sistema consegue trabalhar em cima disso.

**[04:05]** Então isso é extremamente importante, não faça Rate Limiting por fazer simplesmente, crie grupos, preferências, de acordo com a estratégia que a sua empresa está trabalhando, e é aí que a gente começa a perceber cada vez mais como a área de tecnologia está ligada com a área estratégica do negócio, porque essas decisões também influem no negócio em si, muitas vezes esse tipo de decisão, eles não são decisões que vão ficar, vamos dizer assim, a responsabilidade apenas do desenvolvedor, mas sim provavelmente alguém na área de gestão, de outras áreas aí da empresa, legal?

**[04:52]** Próximo vídeo galera, a gente vai falar sobre Circuit Breaker, legal? Então vamos nessa!

---

← [Health check](../m04-resiliencia/f324-m04-a04-health-check.md) · [Circuit breaker](../m04-resiliencia/f324-m04-a06-circuit-breaker.md) →
