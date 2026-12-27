---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 11
titulo: "Expondo capacidades, não modelos físicos"
duracao: "03:28"
status: transcrita
conteudo_id: 18295
video_id: "d4e4e423-4d71-4274-83da-824d319c2567"
temas: []
---

# Expondo capacidades, não modelos físicos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM Proxy e Router](../m03-ai-gateways/fc11-m03-a10-litellm-proxy-e-router.md) · [Governança mínima - acesso, custo e limites](../m03-ai-gateways/fc11-m03-a12-governanca-minima-acesso-custo-e-limites.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Agora que a gente viu o Lite LLM Proxy funcionando de forma simples, a próxima pergunta não é mais se conseguimos colocar uma camada no meio. Isso a gente já entendeu. A pergunta agora é, o que a aplicação deveria pedir para essa camada? Porque existe um erro bem comum aqui. A pessoa coloca um gateway no meio, mas continua fazendo a aplicação pensar exatamente do mesmo jeito. Antes ela chamava diretamente um modelo físico, agora ela chama o proxy, mas continua passando o nome físico do modelo, o provedor específico e todos os detalhes da execução. Nesse caso, você só mudou a topologia, mas não mudou tanto a abstração. A aplicação, ela continua pensando em modelo, não em capacidade. E nas primeiras evoluções que uma gateway técnica acaba permitindo é justamente criar um vocabulário interno para o uso da IA.

**[00:55]** Em vez da... aplicação chamar diretamente um modelo específico, ela pode chamar algo mais próximo da intenção daquele fluxo. Por exemplo, classificador simples, resposta suporte, extração de documento, análise profunda, embedding padrão. Esses nomes, eles não precisam ser os nomes reais dos modelos dos provedores. Eles são nomes internos da arquitetura. E isso muda bastante a forma de evoluir o sistema. Se amanhã você percebe que a classificação simples pode usar um modelo mais barato, você pode trocar isso na configuração da camada. Se percebe que a extração de um documento precisa de um modelo mais forte, você ajusta o mapeamento daquela capacidade. Se um provedor começa a ficar caro ou instável, você pode mudar a implementação por trás daquilo.

**[01:42]** Então, a aplicação não precisa necessariamente saber mais de tudo isso. Ela só precisa saber que existe uma capacidade chamada, por exemplo, classificador simples, só que aqui tem um cuidado importante. Não adianta também criar nomes genéricos demais, como modelo 1, modelo 2, modelo rápido, sem ninguém entender o que significa. O ideal é que o nome represente o uso esperado. Se é para classificação, deixe claro isso aí. Se é para resposta ao usuário, deixe isso mais claro. Se for para análise mais pesada, então é importante que todo mundo tenha clareza em relação a esses nomes, porque senão a gente começa a perder o controle e essa camada... começa também a virar parte do design da aplicação.

**[02:31]** A aplicação passa a depender de capacidades internas da IA e não de provedores externos diretamente. Então, esse é um salto ali que é bem pequeno no código, mas é importante na arquitetura. Então, a mensagem desse vídeo que eu deixaria aqui é, depois que existe um gateway ali na sua frente, a próxima evolução é parar de expor o modelo físico para todo mundo e começar a expor as capacidades internas. A aplicação não deveria ficar perguntando qual modelo eu chamo, Ela deveria perguntar qual capacidade eu preciso usar. E aí, no próximo vídeo, a gente vai olhar para outra decisão que aparece logo depois. Quem pode usar cada uma dessas capacidades?

**[03:20]** Quanto que isso pode custar e quais os limites que precisam existir.

---

← [LiteLLM Proxy e Router](../m03-ai-gateways/fc11-m03-a10-litellm-proxy-e-router.md) · [Governança mínima - acesso, custo e limites](../m03-ai-gateways/fc11-m03-a12-governanca-minima-acesso-custo-e-limites.md) →
