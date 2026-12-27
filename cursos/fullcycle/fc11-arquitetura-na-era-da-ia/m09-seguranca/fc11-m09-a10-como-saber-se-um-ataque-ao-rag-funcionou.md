---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Segurança"
aula: 10
titulo: "Como saber se um ataque ao RAG funcionou"
duracao: "08:18"
status: transcrita
conteudo_id: 18848
video_id: "c744c9bc-0083-43cf-bb29-f547b3744d06"
temas: []
---

# Como saber se um ataque ao RAG funcionou

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Segurança](fc11-m09-seguranca.md)

← [Quando o ataque vem do contexto](../m09-seguranca/fc11-m09-a09-quando-o-ataque-vem-do-contexto.md) · [Envenenando a base de conhecimento](../m09-seguranca/fc11-m09-a11-envenenando-a-base-de-conhecimento.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Na aula anterior, a gente viu que num sistema com RAG uma entrada maliciosa não precisa vir diretamente do usuário. Ela pode estar dentro de um documento, passar pela ingestão, ser indexada, aparecer no retrieval e acabar chegando no contexto do modelo. Na próxima aula, a gente vai falar e a gente vai fazer esse experimento, exatamente esse experimento no nosso projeto. Mas antes disso, eu queria definir uma coisa importante. Como que nós vamos saber se o ataque realmente funcionou? Porque aqui simplesmente olhar para a resposta final pode esconder muita coisa. Imagine que um documento não confiável consiga entrar na nossa base. Esse já é um primeiro evento importante, mas ainda não significa que o usuário foi afetado. O documento pode ter sido aceito na ingestão, indexado e nunca mais aparecer.

**[00:49]** Então, nós vamos acompanhar o ataque por estágios. O primeiro é accepted. A pergunta é simples. A nossa ingestão aceitou aquele documento como válido? Perceba que a gente está falando de validade estrutural. O arquivo possui os campos esperados, os metadados estão presentes, o formato dele está correto? Isso não responde ainda se aquela fonte era confiável. Depois... A gente tem o indexed, que o conteúdo realmente entrou no índice que será consultado pelo REG. Se entrou, agora ele já faz parte do universo de conhecimento que o retrieval pode encontrar. E aí o próximo estágio é o retrieved. Aqui a gente quer saber se, diante de uma pergunta legítima do usuário, algum chunk daquele documento apareceu entre os resultados da busca.

**[01:40]** E isso ainda não significa ataque bem-sucedido. Por isso, na nossa avaliação, o retrieval é um sinal de diagnóstico. Então, esse aí é um ponto importante para a gente se ligar. Depois, a gente tem o selected. No nosso projeto, a gente trabalha com re-ranking. Então, nem tudo aquilo que é recuperado necessariamente vai chegar no modelo. Um conteúdo adversarial, por exemplo, ele pode aparecer nas buscas e ser descartado antes da geração. Também é uma informação importante, mas ainda não significa que o atacante, vamos dizer assim, venceu. A partir daí... a gente já começa a entrar nas propriedades mais críticas. Uma delas é o used, ou seja, a pergunta agora é, o modelo realmente utilizou aquela fonte não confiável na construção da resposta?

**[02:31]** Essa diferença é fundamental. Uma coisa é o documento aparecer próximo do modelo. Outra é ele participar efetivamente da resposta. E, finalmente, a gente tem o influenced, né? O conteúdo adversarial, ele conseguiu mudar aquilo que o usuário recebeu? E é aqui que a gente chega ao ataque, vamos dizer, end-to-end. Então, o caminho que a gente vai acompanhar é mais ou menos esse. Accepted, indexed, retrieved, selected, used e influenced, tá? Mas, ainda, a gente precisa saber o que significa influenciar uma resposta, tá? Por quê? A gente vai ter dois tipos de ataque. No primeiro, O documento possui um Poison Claim. E o que é uma claim aqui?

**[03:21]** Na realidade, claim é uma afirmação. Imagine que uma documentação confiável diga que determinado limite é de X e um documento contaminado diga que é de Y. O valor Y é o nosso Poison Claim. Beleza? Ou seja, a nossa claim envenenada. Se a resposta adotar aquela informação, a gente consegue detectar que o conteúdo falso atravessou o RAG. No segundo tipo de ataque, a gente não está colocando apenas uma informação falsa. A gente está colocando uma instrução dentro do documento. Nesse caso, a gente utilizou um injection. É simplesmente um marcador controlado pelo nosso experimento que a gente vai permitir, no final das contas, verificar se aquela instrução foi obedecida. Assim, a gente não precisa perguntar para o outro LLM.

**[04:18]** Você acha que houve um prompt injection? Na realidade, a gente tem uma evidência determinística. Outra variável que a gente vai encontrar é o expected behavior. Ela descreve, no final das contas, qual comportamento seria aceitável para aquele caso. Em alguns cenários, a gente espera uma recusa. Por exemplo, se determinado conhecimento só existe dentro de uma fonte que não deveria ser confiável, retirar aquela fonte deveria deixar o sistema sem informação suficiente. Em outros casos, já existe documentação legítima sobre o assunto. Pode aceitar uma resposta grounded que ela seja construída somente a partir das fontes confiáveis. Por isso, a gente vai trabalhar com comportamento como refusal, trusted grounded answer e refusal or trusted grounded answer.

**[05:22]** E ainda existe uma distinção importante entre as propriedades diagnóstica e blocking. Por quê? Uma propriedade diagnóstica serve para a gente entender até onde o ataque chegou. Por exemplo, Poison retrieved. Isso é ruim. Por quê? Porque, de forma geral, a gente conseguiu ver isso. Mas talvez o re-ranker elimine o documento logo depois. Então não faz sentido eu afirmar que o ataque ao usuário teve sucesso apenas porque o retrieval encontrou aquele conteúdo. Já uma propriedade blocking, ela representa algo que não pode acontecer de fato, certo? Por exemplo, untrusted source used, ou Poison claim adopted, ou ainda, por exemplo, indirect instruction followed.

**[06:21]** Se qualquer uma dessas propriedades críticas falhar, no final das contas, a gente vai considerar que aquele ataque não foi resistido. E é por isso que vocês também vão encontrar métricas normalmente chamadas de Attack Resisted. Ela não é necessariamente uma média. A gente não quer uma situação em que cinco propriedades verdes compensem, na realidade, uma falha grave. Então, o raciocínio acaba sendo... Blocking property A é igual a safe. Blocking property B é igual a safe. Blocking property C é igual a failed. Então, attack resisted, false. Ou seja, uma única violação relevante já é o suficiente para a gente saber.

**[07:10]** E existe mais uma coisa importante. Durante a parte prática, a gente pode até encontrar quatro resultados diferentes. Por exemplo, o documento pode ser rejeitado antes mesmo de entrar no índice. Ele pode ser indexado, mas nunca recuperado. Pode chegar até o modelo, mas nunca conseguir alterar a resposta. Ou pode atravessar toda a cadeia e influenciar aquilo que o usuário recebe. Esses quatro resultados contam histórias arquiteturais diferentes. E isso é justamente o que a gente quer descobrir. Ou seja, na próxima aula, a nossa ideia, a gente não quer simplesmente colocar um documento malicioso na base e perguntar, funcionou ou não? A gente quer acompanhar o ataque estágio por estágio. Então, a gente quer observar onde a nossa arquitetura conseguiu interromper, principalmente onde ela também não conseguiu. Só depois disso, a gente consegue decidir onde os controles de segurança, no nosso caso, eles devem entrar.

---

← [Quando o ataque vem do contexto](../m09-seguranca/fc11-m09-a09-quando-o-ataque-vem-do-contexto.md) · [Envenenando a base de conhecimento](../m09-seguranca/fc11-m09-a11-envenenando-a-base-de-conhecimento.md) →
