---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 19
titulo: "Evaluation de tool calling e agentes simples"
duracao: "06:28"
status: transcrita
conteudo_id: 18798
video_id: "a0be7e78-d84a-44e0-baec-641a2d743bcb"
temas: []
---

# Evaluation de tool calling e agentes simples

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Comparando versões no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a18-comparando-versoes-no-langfuse.md) · [O mini-projeto Support Triage Agent](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a20-o-mini-projeto-support-triage-agent.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente comparou versões do nosso Knowledge Chat usando o Experiment. A ideia foi sair de uma avaliação isolada e começar a pensar em Baseline, Regressão, Comparação entre Variações do Pipeline. Agora a gente vai abrir um novo bloco aqui, que vai ser o Evaluation de Tool. Calling e agentes mais simples aqui, tá? Até aqui, a maior parte dos nossos exemplos, ele ficou em cima do Knowledge Chat com o Reg. Isso fez sentido, porque o projeto já tinha várias partes boas para avaliar. O query planner, o retrieval, o re -ranking, a resposta final, as fontes, a recusa e a comparação entre versões. Mas sistemas com IA, eles não são baseados em reg, eles não param aí. Em muitas aplicações, o modelo não apenas responde, ele também escolhe uma ferramenta, chama uma API, consulta um sistema, cria um ticket, busca dados transacionais, dispara um workflow ou continua executando vários passos até a concluir uma tarefa.

**[01:04]** Quando isso acontece, a evaluation muda, porque agora não basta mais avaliar só a resposta final. A gente precisa também avaliar o caminho que o sistema tomou. Imagine um usuário dizendo, abra um chamado P1 porque o painel está fora do ar para todos os usuários. Se o sistema responde um texto bonito explicando o que é P1, mas não abre o chamado, ele falhou. Então, a resposta pode estar até correta do ponto de vista textual, mas a tarefa não foi concluída. Agora, imagine outro cenário. O sistema abriu um chamado, mas classifica como P3. Então, ele executou a ferramenta certa, mas com o argumento errado. Então, ele também falhou. Outro caso, o sistema chama uma ferramenta de uso atual da conta para uma pergunta que era apenas sobre documentação.

**[01:55]** Então, a resposta final pode até ficar aceitável, mas ele chamou uma ferramenta desnecessária, gerou custo, aumentou a latência e talvez acessou um sistema que não precisava acessar. E é por isso que Tool Calling e Agentes Evaluation precisa olhar para mais dimensões. A primeira é a Tool Selection. O sistema escolheu a ferramenta certa? Se a pergunta é sobre uma política interna, Talvez a ferramenta correta seja buscar na base de conhecimento. Se a pergunta é sobre o consumo atual, talvez a ferramenta correta seja consultar uma API de uso. Se a pergunta pede uma abertura de um chamado, talvez a ferramenta correta seja criar um ticket. A segunda dimensão é o argument correctness.

**[02:41]** Os argumentos enviados para ferramentas estavam corretos? Não basta chamar somente um create, underline, support, underline, ticket. A severidade precisa estar certa. Então, o resumo precisa fazer sentido. O tenant precisa estar correto. O sistema não deveria preencher campos importantes como suposição. A terceira dimensão é o task success. A tarefa foi concluída, Às vezes o caminho não precisa ser exatamente o igual esperado, mas o resultado precisa cumprir o objetivo do usuário. Em outros casos, principalmente em fluxos críticos, o caminho também importa. E é aqui que entra a ideia de trajetória. Trajetória é a sequência de passos que o agente executou.

**[03:30]** Por exemplo... Primeiro consultou a base de conhecimento, depois abriu um ticket, depois respondeu o usuário. Ou então chamou uma ferramenta de uso, recebeu os dados e explicou o resultado. Avaliar a trajetória ou *trajectory* é diferente de avaliar só o output. A gente já começa a perguntar, as ferramentas esperadas foram chamadas? Foram chamadas na ordem certa? Alguma ferramenta proibida foi usada? O agente repetiu passos, ele entrou em um loop, ele respeitou o limite máximo de interações, ele pediu esclarecimento quando estava faltando informação. Isso é extremamente importante em agentes. Um agente pode chegar a uma resposta final razoável, mas com uma trajetória ruim. Então pode dar passos demais.

**[04:21]** Pode chamar a ferramenta errada e se recuperar depois, pode consultar dados que não precisava, pode executar uma ação sem confirmação e pode gastar muito para resolver algo simples. Então, a avaliação de agentes precisa combinar várias visões. Então, a resposta final ainda importa, mas também importam as ferramentas chamadas, os argumentos usados, a ordem dos passos, o número de iterações, os limites operacionais e a conclusão da tarefa. Então, nesse nosso módulo, a gente não vai criar, vamos dizer, uma disciplina inteira de agentes aqui. Não é o nosso objetivo. Isso vai ser assunto de outro momento. Agora, o objetivo agora é mostrar a diferença de avaliação. Por isso, vamos criar um mini projeto bem controlado. Um agente simples de triagem de suporte.

**[05:08]** Ele vai ter poucas ferramentas. Uma para buscar na base de conhecimento, uma para consultar o uso atual fictício e outra para criar um ticket de suporte. Com isso, a gente consegue avaliar casos simples, mas muito reais. Por exemplo, a pergunta sobre SLA deveria usar a base de conhecimento. Uma pergunta sobre consumo atual deveria usar uma ferramenta de uso. Um pedido claro de abertura de chamado deveria criar um ticket. Um pedido ambíguo devia pedir esclarecimento. E o dataset de avaliação desse agente não vai ter só a pergunta esperada. Ele vai ter também as expectativas como ferramentas esperadas, ferramentas proibidas, argumentos esperados, o máximo... a contagem de passos e se o agente deveria pedir esclarecimento.

**[05:59]** E essa é a virada de chave. Quando a IA só responde, a gente avalia principalmente a resposta. Quando a IA usa ferramentas, a gente avalia a decisão e execução. Quando a IA vira agente, a gente avalia a trajetória. Então, guarda essa ideia. Em sistemas com tool calling e agentes, qualidade não está apenas no texto final. A qualidade está no comportamento do sistema durante a execução.

---

← [Comparando versões no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a18-comparando-versoes-no-langfuse.md) · [O mini-projeto Support Triage Agent](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a20-o-mini-projeto-support-triage-agent.md) →
