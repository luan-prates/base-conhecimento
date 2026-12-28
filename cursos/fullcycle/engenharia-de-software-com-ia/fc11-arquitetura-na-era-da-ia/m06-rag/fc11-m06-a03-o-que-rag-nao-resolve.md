---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 3
titulo: "O que RAG não resolve"
duracao: "06:24"
status: transcrita
conteudo_id: 18405
video_id: "76c65ab7-396d-4eb5-bcb4-bb339c93afce"
temas: []
---

# O que RAG não resolve

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [O que é RAG](../m06-rag/fc11-m06-a02-o-que-e-rag.md) · [RAG vs outras estratégias arquiteturais](../m06-rag/fc11-m06-a04-rag-vs-outras-estrategias-arquiteturais.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente entendeu o que é RAG. A gente viu que a ideia principal é recuperar informações externas, colocar esse contexto na entrada do modelo e deixar o modelo gerar uma resposta baseada naquele conteúdo. Agora, antes de começar a implementar isso, a gente precisa entender um ponto muito importante. RAG não resolve qualquer problema. E esse cuidado é fundamental, porque quando uma tecnologia começa a ficar popular, a tendência é tentar usar ela em tudo. A pessoa vê um problema envolvendo pergunta, resposta, documento, dado, informação e já pensa, vou colocar um RAG aqui. Só que nem todo problema de informação é um problema de RAG. RAG faz muito sentido quando a resposta depende de conhecimento externo em formato de documento, política, PAC, manual, contrato, documentação, artigo ou base interna. Ou seja, quando existe uma fonte textual que precisa ser recuperada para ajudar o modelo a responder.

**[01:04]** Agora, se a resposta depende do estado atual de um sistema, talvez RAG não seja a melhor solução. Por exemplo, se o usuário pergunta qual foi o último pagamento do aluno João, isso não deveria ser respondido buscando em um documento. Isso provavelmente deveria vir de um banco de dados, de uma API ou de alguma ferramenta que consulta o sistema financeiro. A resposta depende de um dado transacional, ao vivo, vamos dizer assim, que acaba mudando ali o tempo todo. Outro exemplo é, cancele a matrícula desse aluno. Isso também não é RAG. Aqui a gente não está falando de recuperar conhecimento para responder. A gente está falando de executar uma ação dentro do sistema. Isso entra muito mais em workflow, tool calling, automação, regras de negócio e autorização. Agora, se a pergunta for...

**[01:57]** Qual é a política de cancelamento para alunos do plano Enterprise? Aí sim... Começa a fazer mais sentido pensar em RAG, porque a resposta provavelmente está em algum documento interno, em alguma política comercial ou em alguma base de conhecimento. Então, uma primeira separação importante é essa. RAG é para recuperar conhecimento, não é para substituir banco de dados, não é para consultar qualquer dado ao vivo, ali vindo da aplicação, e também não é para executar alguma ação no sistema. Um outro ponto importante, É, RAG não garante verdade. Isso parece contraditório no começo, porque a gente usa RAG justamente para melhorar a resposta. Mas melhorar não significa garantir. Se o documento estiver errado, o RAG pode trazer uma resposta errada.

**[02:47]** Se o documento estiver antigo, a resposta pode estar desatualizada. Se a busca recuperar o trecho errado, o modelo pode gerar uma resposta até bonita, bem escrita, mas baseada... num contexto errado. Então o RAG não elimina a alucinação automaticamente. Ele reduz o risco quando o contexto é certo, É recuperado e usado ali corretamente. Mas se o pipeline falha, a resposta também pode falhar. E aqui entra um outro ponto. RAG não conserta uma base ruim. Se os documentos estão bagunçados, duplicados, contraditórios, sem versão, sem metadados, sem dono e sem processo de atualização, o problema não desaparece só porque a gente colocou embeddings em um banco vetorial ali no meio.

**[03:33]** Às vezes ele fica até mais perigoso porque a resposta final parece inteligente, mas por trás está usando uma base desorganizada. Reg também não resolve permissão sozinho. Se o usuário pode acessar um documento de um produto, de um tenant ou de um plano específico, essa permissão precisa ser aplicada antes do contexto chegar ao modelo. Não adianta recuperar um documento privado, colocar no prompt e pedir para o modelo não usar aquilo. O controle precisa estar na arquitetura da aplicação, não só na instrução do prompt. E tem mais um limite importante. Custo. RAG não é de graça. Existe um custo para gerar embeddings, custo para armazenar vetores, custo para fazer busca, custo de infraestrutura e principalmente de tokens na hora de montar o contexto para o modelo.

**[04:23]** Quando a aplicação recupera vários chunks e coloca tudo dentro do prompt, esses trechos viram input tokens. E quanto mais contexto você manda, maior pode ser o custo e maior também pode ser a latência. Então o RAG, só porque parece moderno ou qualquer coisa desse tipo, pode deixar a aplicação mais cara, mais lenta, mais complexa, sem melhorar a qualidade da resposta. Às vezes a base é pequena e cabe no contexto do modelo. Às vezes cache resolve. Às vezes uma consulta SQL vai resolver. Muitas vezes uma chamada de API é melhor. O ponto é que RAG precisa entrar porque existe um problema real de recuperação de conhecimento, não porque virou um padrão ou é alguma coisa que todo mundo acaba utilizando de forma geral. Na prática, um RAG bem desenhado pode ajudar a controlar custos porque evita mandar documentos enormes e permite recuperar apenas o que importa.

**[05:23]** Mas um RAG mal desenhado pode fazer o contrário, buscar contexto demais, mandar token demais e ainda assim responder mais. Então, a mensagem principal dessa aula é, RAG é uma peça importante, mas ela não é arquitetura inteira. Ela resolve muito bem o problema de recuperar contexto relevante em uma base de conhecimento. Mas ela não substitui um banco de dados, não substitui API, não substitui as suas regras de negócio, autorização, ações, etc. Ou seja, antes de implementar RAG, a gente precisa saber quando ele faz sentido e quando ele não faz. Porque usar RAG apenas para poder aumentar custo, latência e deixar o seu sistema mais complexo, sem dúvidas, não vai valer a pena. No próximo vídeo... a gente vai comparar o RAG com outras estratégias como Long Context, Cache, SQL, API, Socket Calling e Fine Tuning.

**[06:16]** Isso vai ajudar a posicionar melhor cada solução dentro da arquitetura.

---

← [O que é RAG](../m06-rag/fc11-m06-a02-o-que-e-rag.md) · [RAG vs outras estratégias arquiteturais](../m06-rag/fc11-m06-a04-rag-vs-outras-estrategias-arquiteturais.md) →
