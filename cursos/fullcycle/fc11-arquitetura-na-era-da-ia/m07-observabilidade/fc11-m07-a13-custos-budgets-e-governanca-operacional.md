---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 13
titulo: "Custos, budgets e governança operacional"
duracao: "06:22"
status: transcrita
conteudo_id: 18760
video_id: "dff4e7f0-327d-4be4-b068-88ee1079739e"
temas: []
---

# Custos, budgets e governança operacional

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Ferramentas de mercado e categorias de observabilidade](../m07-observabilidade/fc11-m07-a12-ferramentas-de-mercado-e-categorias-de.md) · [Aplicando limites simples por tenant, feature e modelo](../m07-observabilidade/fc11-m07-a14-aplicando-limites-simples-por-tenant-feature-e.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior, a gente falou sobre categorias de ferramentas de observabilidade, tá? Agora... Quando a gente começa a medir tokens, modelo, latência, quantidade de chamadas, custo e tudo mais, a nossa primeira reação vai ser criar dashboards. Isso ajuda muito, mas um dashboard sozinho não impede uma aplicação de gastar demais, chamar o modelo errado ou permitir que uma feature consuma muito mais do que ela deveria no final das contas. E é aqui que entra a governança operacional. Então vamos lá, a governança operacional é transformar aquilo que a arquitetura decidiu em regras executáveis.

**[00:46]** Não é só olhar o que aconteceu depois, é definir limites antes, acompanhar durante e reagir quando algo sai ali do esperado. Em aplicações com IA, o custo precisa ser tratado como parte da arquitetura. E isso acontece porque cada decisão técnica pode afetar diretamente o valor da requisição. Se o aumento do contexto enviado ao modelo, o aumento de tokens de entrada, acaba acontecendo tudo isso. Se eu deixo o modelo responder, inclusive, sei lá, texto muito longo, a gente começa também a ter aumento no token de saída. Então, se eu adiciono uma query planner, um re-ranking na chamada final, talvez eu tenha, sei lá, três chamadas no modelo dentro de uma única interação. Se um agente entra em loop, o custo pode crescer sem o usuário perceber.

**[01:35]** Então, a pergunta não é apenas quanto essa chamada custou. Na realidade, a pergunta melhor é: essa chamada deveria poder custar isso? E essa diferença é importante. Por quê? Se eu tenho uma feature simples, como classificar uma mensagem, talvez ela não possua, vamos dizer, ela não vai precisar utilizar um modelo caro. Se eu tenho uma feature crítica, como gerar um relatório importante para um cliente em enterprise, talvez um modelo mais caro, nesse caso, faz sentido. Se eu tiver um tenant em um plano gratuito, talvez ele tenha um orçamento menor. Se eu tenho um cliente corporativo, talvez o orçamento seja maior, mas ainda assim precisa de limite. E isso nos leva a budget.

**[02:24]** Budget pode ser por tenant, por usuário, por feature, por modelo ou por período. Por exemplo, um tenant pode ter um limite mensal de custo. Uma feature pode ter um limite máximo por requisição. Um modelo pode ser permitido apenas em certos fluxos. Um usuário pode ter limite de chamadas por minuto. Uma geração pode ter limite de output de tokens. Então, essas regras ajudam a gente a evitar surpresa. Mas o ponto não é só bloquear. Às vezes a aplicação pode degradar o comportamento. Se o budget está perto do limite, ela pode usar um modelo mais barato. Se o contexto está grande demais, ela pode reduzir a quantidade de chunks. Se a ferramenta externa está lenta, ela pode retornar uma resposta parcial.

**[03:12]** Se o modelo premium não está autorizado, por exemplo, pode cair para um fluxo mais simples. Então, isso é chamado de degraded mode. Então, ao invés de a aplicação simplesmente falhar, ela opera num modo mais limitado, mas controlado. O outro ponto é o allow list de modelos. Em uma arquitetura mais madura, o código não deve poder chamar qualquer modelo porque alguém mudou uma variável. A aplicação pode ter uma política dizendo quais são os modelos permitidos para cada feature. Por exemplo, o reg de suporte usa um modelo específico, a classificação usa outro. Uma análise mais pesada pode usar um terceiro modelo, mas apenas para determinados tenants.

**[03:58]** E isso evita que o custo e comportamento virem decisões espalhadas ali no código. Também vale pensar em limites por etapa. Em um reg, talvez o query planner tenha um custo aceitável, o re-rank outro, a geração final no outro. Num agente, talvez exista um limite máximo de passos. Numa tool calling, talvez a gente tenha um limite de retries. Numa geração de relatório, talvez exista um limite de tempo ou necessidade de rodar isso de forma assíncrona. Percebe que a governança não é uma planilha financeira. Ela é um controle realmente operacional do comportamento da aplicação. E é aqui que a observabilidade entra como base. Sem telemetria, você não sabe quanto cada feature custa.

**[04:47]** Sem tokens, você não entende consumo. Sem o request ID, você não investiga uma execução específica. Sem o modelo usado, você não compara o comportamento. E sem tenant e sem feature, você não sabe... Quem gerou o custo? Sem traces, você não sabe em qual etapa aquele custo apareceu. Mas depois de medir, no final das contas, você precisa agir. A arquitetura precisa responder perguntas como quando bloquear, quando reduzir, quando trocar o modelo, quando exigir aprovação, quando registrar um alerta, quando avisar o usuário, quando adicionar fallback, quando desligar temporariamente uma feature. No nosso projeto, a gente já tem várias informações necessárias para isso. Por exemplo, request ID, os modelos, os tokens, o tempo, o custo estimado, o tenant, a feature, o uso de re-rank, a quantidade de chunks e tudo mais. O próximo passo prático é usar, por exemplo, esses sinais para aplicar política simples. A ideia não é criar um sistema, por exemplo, de billing completo.

**[05:50]** O objetivo é mostrar o princípio que uma feature de A... deve operar dentro de limites específicos. Então, essa mensagem principal dessa aula é que a observabilidade mostra o que está acontecendo, mas a governança define o que pode acontecer. Em sistemas com IA, essa diferença é fundamental porque o custo, latência e comportamento podem variar muito mais do que uma aplicação tradicional. Então, no próximo vídeo, a gente vai seguir nessa linha.

---

← [Ferramentas de mercado e categorias de observabilidade](../m07-observabilidade/fc11-m07-a12-ferramentas-de-mercado-e-categorias-de.md) · [Aplicando limites simples por tenant, feature e modelo](../m07-observabilidade/fc11-m07-a14-aplicando-limites-simples-por-tenant-feature-e.md) →
