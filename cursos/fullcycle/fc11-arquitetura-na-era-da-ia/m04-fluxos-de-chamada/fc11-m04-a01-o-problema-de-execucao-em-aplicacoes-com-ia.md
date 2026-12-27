---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 1
titulo: "O problema de execução em aplicações com IA"
duracao: "04:44"
status: transcrita
conteudo_id: 18311
video_id: "055384d7-1444-429a-ba3f-5d3dc39c3061"
temas: []
---

# O problema de execução em aplicações com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [Fallback com modelo fraco](../m03-ai-gateways/fc11-m03-a18-fallback-com-modelo-fraco.md) · [Quando uma chamada síncrona ainda faz sentido](../m04-fluxos-de-chamada/fc11-m04-a02-quando-uma-chamada-sincrona-ainda-faz-sentido.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No capítulo anterior a gente organizou, vamos dizer assim, entendeu melhor como é que a gente faz integrações com diversos modelos, tendo de forma geral uma camada de abstração um pouco maior para a gente trabalhar com compatibilidade ou eventualmente um componente novo como uma AI Gateway ou algo desse tipo. Então isso nos ajudou a gente falar sobre controlar um pouco mais a... as chamadas, a gente entendeu um processo de fallback, tem um mínimo ali de governança de forma geral, tá? Mas, quando esse tipo de coisa existe, começa a aparecer uma nova pergunta no meio de tudo isso, que é, como que essa chamada que a gente faz, né, pra IA, ela entra no fluxo real do nosso software.

**[00:51]** Porque uma coisa é a gente conseguir chamar o modelo de forma organizada. Outra coisa é decidir se o usuário vai esperar a resposta na hora, se ele vai acompanhar a resposta chegando em partes, ou se aquilo deveria ficar sem um processo, vamos dizer assim, em background. Então, esse é o ponto central desse capítulo. Quando a gente desenvolve uma aplicação tradicional, principalmente uma aplicação web, é muito comum pensar em um request e response. O usuário faz uma ação, a aplicação recebe a requisição, processa alguma coisa, talvez busca alguma coisa no banco de dados, chama uma API externa, monta uma resposta e devolve. Então, esse é o fluxo muito natural para muita coisa que a gente está acostumado. Ele funciona muito bem para criar cadastro, fazer busca, atualizar registro, aplicar regra de negócio mais direta. Agora, quando a gente faz uma chamada para IA, vamos dizer assim, nem sempre...

**[01:49]** essas chamadas vão se comportar como a gente está acostumado nessas chamadas comuns. Às vezes ela vai responder rápido, às vezes ela vai demorar um pouco mais, às vezes as respostas vêm em partes, às vezes a IA precisa analisar um texto maior, gerar uma explicação, resumir documento, processar várias informações, construir uma resposta mais elaborada. E se a gente tratar tudo isso sempre da mesma forma, como se fosse apenas mais uma chamada bloqueante dentro de uma requisição, a experiência ali para o usuário começa a ficar muito ruim. O usuário clica no botão e fica esperando, a tela não dá feedback, o back-end segura a conexão, o tempo vai passando, pode estourar o timeout, a pessoa, sei lá, pode clicar de novo achando que não funcionou, a aplicação, sei lá, gera e replica a mesma tarefa, ou seja...

**[02:40]** a gente começa a ter um problema no fluxo de como que é desenhado em torno da IA. Então aqui a discussão não é sobre qual modelo utilizar, também não é sobre qual provider, gateway ou fallback entre modelos. Isso aí já ficou bem claro para a gente no outro capítulo. A pergunta aqui é outra. Qual fluxo é o fluxo de execução correto para determinada feature que eu vou utilizar utilizando IA? Em alguns casos, uma chamada assíncrona faz sentido. Por exemplo, se a aplicação recebe um ticket de suporte e só precisa classificar rapidamente aquele ticket como cobrança, como suporte técnico, como uma dúvida comercial. Talvez faça sentido a gente esperar a resposta e devolver um JSON logo em seguida. Agora, se a IA vai gerar uma explicação mais longa para o usuário, talvez um streaming seja uma opção melhor. Não porque a IA ficou mais rápida, mas porque a percepção que o usuário tem vai mudar.

**[03:34]** O usuário começa a ver alguma coisa já acontecendo. A resposta começa a aparecer aos poucos e isso aí já melhora bastante a experiência. E aí a gente tem casos que nem o síncrono, nem com o streaming vai nos ajudar. Na realidade, a aplicação às vezes vai analisar um documento muito grande e ter que gerar um relatório. E aí, nesse caso, talvez seja certo a gente criar um job, jogar para uma fila ou alguma coisa desse tipo, processar em background e depois a gente dá um jeito do usuário acompanhar. Isso não é nenhuma novidade quando a gente tem que trabalhar com requisições mais pesadas dos dias de hoje. Então, você consegue perceber como é que essa discussão acaba mudando no meio dessa história? Uma feature com IA pode até funcionar tecnicamente da forma como a gente faz, mas, na prática, para o usuário final, a percepção é diferente e aí que a gente tem que tomar cuidado.

**[04:27]** Então, no próximo vídeo, a gente vai começar pelo caso mais simples, que é uma chamada assíncrona. Tem o seu lugar, mas a gente precisa entender bem quando faz sentido e quando ela começa a virar um problema. Beleza? Então, vamos nessa.

---

← [Fallback com modelo fraco](../m03-ai-gateways/fc11-m03-a18-fallback-com-modelo-fraco.md) · [Quando uma chamada síncrona ainda faz sentido](../m04-fluxos-de-chamada/fc11-m04-a02-quando-uma-chamada-sincrona-ainda-faz-sentido.md) →
