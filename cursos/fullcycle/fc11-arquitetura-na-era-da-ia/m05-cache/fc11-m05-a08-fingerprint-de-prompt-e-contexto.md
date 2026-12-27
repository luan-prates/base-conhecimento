---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 8
titulo: "Fingerprint de prompt e contexto"
duracao: "04:44"
status: transcrita
conteudo_id: 18343
video_id: "8be9bf31-c143-4205-baaa-33f715a4cc52"
temas: []
---

# Fingerprint de prompt e contexto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Cache exato com cache-aside](../m05-cache/fc11-m05-a07-cache-exato-com-cache-aside.md) · [Cache com fingerprint](../m05-cache/fc11-m05-a09-cache-com-fingerprint.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente implementou o primeiro cache exato no nosso analisador de tickets. A aplicação passou a olhar para o cache antes de chamar IA. Se a mesma mensagem aparecesse de novo, a resposta vinha do cache e o contador de chamadas para o modelo ali não aumentava. E isso já mostrou o primeiro ganho e agora a gente precisa corrigir uma simplificação que a gente fez de propósito. Até agora, a chave de cache está muito dependente da mensagem do usuário. A gente normaliza o texto, gera uma chave e usa aquilo para decidir se a resposta pode ser reaproveitada. Para a primeira versão, tudo bem. Mas em uma aplicação real, a resposta da IA não depende só da mensagem. Ela depende do prompt utilizado, depende das regras de classificação, depende do modelo ou pelo menos da capacidade do modelo que você escolheu usar.

**[00:54]** E pode depender de qualquer contexto relevante que entrou naquela chamada. Então, quando a gente fala em fingerprint, a ideia é justamente essa, criar uma assinatura do contexto que gerou aquela resposta. Não é só perguntar, essa mensagem já apareceu antes? A pergunta melhor é, essa mensagem já apareceu antes dentro do mesmo contexto de execução? Vamos voltar para o nosso analisador de ticket. Imagine que hoje... o prompt classifique o ticket em billing, technical support, account, cancellation e order. A aplicação chama o modelo e classifica a mensagem e salva no cache. Agora imagina que amanhã eu melhoro o prompt. Talvez eu deixe mais claro quando algo deve ser billing e quando algo deve ser cancellation.

**[01:43]** Ou talvez eu mude uma regra e digo que pedidos de reembolso não devem mais cair como cobrança, mas em algum outro tipo de atendimento. A mensagem do usuário pode ser exatamente a mesma, mas o comportamento esperado da aplicação mudou. Se a chave de cache só usa o texto normalizado, a aplicação pode continuar retornando uma resposta antiga, criada com uma versão anterior do prompt. Tecnicamente, o cache funcionou, arquiteturalmente, ele errou. Por isso, a gente começa a colocar versão nova na chave, algo como... Uma cache key é igual a um hash que tem um prompt version mais rules version mais model capability mais normalized text.

**[02:33]** Então, o prompt version representa a versão do prompt que gerou a resposta. O rules version representa a versão das regras que a aplicação está utilizando. O model capability representa o tipo de modelo ou capacidade esperada. naquele fluxo. E o normalized text continua sendo a entrada do usuário num formato previsível. Com isso, se eu mudar o prompt, a chave muda. Se eu mudar a regra, a chave vai mudar. Se eu decidir que aquele fluxo agora precisa de outro tipo de modelo, a chave também vai mudar. E esse é um detalhe importante. O fingerprint não é só gerar uma string bonita. Ele é uma forma de evitar que a aplicação misture respostas que parecem iguais por fora, Mas que foram produzidas em condições diferentes.

**[03:25]** Também não precisa complicar demais. Nessa etapa, a gente não vai criar um sistema sofisticado de versionamento de prompt. Vamos apenas deixar essas versões mais explícitas no código para mostrar o princípio. Algo como prompt v1, rules v1 e fastmod. Depois, quando... uma dessas partes mudar, a própria chave do cache tem que mudar naturalmente. Isso torna a invalidação mais previsível, em vez de precisar apagar manualmente tudo que o prompt muda, você simplesmente vai lá e muda a versão. O cache antigo continua armazenado, mas deixa de ser usado por aquele fluxo novo. Essa é uma diferença importante entre cache, vamos dizer, ingênuo e cache pensado para aplicação com IA. O cache mais ingênuo, ele olha só para a entrada. O cache com fingerprint, ele olha para a entrada e para o contexto que dá significado à resposta.

**[04:24]** No próximo vídeo prático, a gente vai evoluir o projeto para fazer exatamente isso. Sair de uma chave baseada só na mensagem normalizada e passar a gerar a chave considerando, Prompt Version, Rules Version e Model Capability e o texto normalizado. Então, vamos nessa.

---

← [Cache exato com cache-aside](../m05-cache/fc11-m05-a07-cache-exato-com-cache-aside.md) · [Cache com fingerprint](../m05-cache/fc11-m05-a09-cache-com-fingerprint.md) →
