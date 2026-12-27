---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 4
titulo: "RAG vs outras estratégias arquiteturais"
duracao: "06:09"
status: transcrita
conteudo_id: 19128
video_id: "803a99b3-eaf4-4526-8be0-6b0fe841c985"
temas: []
---

# RAG vs outras estratégias arquiteturais

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [O que RAG não resolve](../m06-rag/fc11-m06-a03-o-que-rag-nao-resolve.md) · [Entendendo o Projeto Prático](../m06-rag/fc11-m06-a05-entendendo-o-projeto-pratico.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre o que o Reg não resolve. A gente viu que o Reg não substitui banco de dados, não substitui API, não executa ações no sistema e também não deve ser usado só porque parece moderno. Agora a gente vai dar um próximo passo, comparar o Reg com outras estratégias que podem aparecer na arquitetura de uma aplicação com IA. E aqui tem uma pergunta que ajuda muito. Onde está a informação que eu preciso usar para responder ou agir? Dependendo da resposta, a solução muda. Se a informação está em documentos, políticas, packs, manuais, contratos, páginas internas ou bases de conhecimento, REG começa a fazer sentido porque a ideia é recuperar trechos relevantes dessa base e entregar o contexto para o modelo responder.

**[00:49]** Mas se a informação está numa tabela em um sistema transacional ou está numa API, talvez o REG seja o caminho errado. Por exemplo, se eu quero saber quantos alunos estão ativos num sistema na minha turma, isso não é um problema de REG, é uma consulta de banco, API ou algum serviço interno. A IA pode ajudar a explicar o resultado depois, mas a origem da informação precisa vir no sistema correto. Então, uma comparação importante é REG versus SQL e API. SQL e API, são melhores quando a resposta depende de dado estruturado, estado atual ou informação transacional. Reg é melhor quando a resposta depende de conhecimento textual espalhado em documentos e difícil de consultar apenas com uma query tradicional.

**[01:37]** Agora, existe um outro caminho que ganhou força com modelos de contexto maior. Simplesmente colocar muita informação direto no prompt. Isso pode funcionar muito bem quando a base é pequena. Se você tem um documento de duas páginas, um contrato curto, uma política simples ou um conjunto pequeno de regras, talvez você não precise montar um Reg completo. Você pode colocar aquele conteúdo no contexto e pedir para o modelo responder com base nele. Isso é mais simples, menos componentes, menos índices, menos pipelines, menos moving parts. Mas tem um limite. Quando a base cresce, quando os documentos mudam com frequência, quando existem permissões diferentes, quando você precisa buscar só uma parte específica, quando você precisa citar fonte, quando precisa controlar custo, latência, mandar tudo para um prompt começa a ficar pesado.

**[02:29]** Você aumenta input tokens, aumenta custo, aumenta latência e ainda pode colocar contexto demais para o modelo processar. Então, long context não elimina RAG. Ele reduz alguns casos onde antes a gente talvez precisasse de Reg. Mas quando a base é grande, a dinâmica precisa de recuperação seletiva. Reg continua fazendo sentido. Outra comparação é Reg versus cache. Cache entra quando eu quero reaproveitar... que algo já foi calculado, buscado ou respondido. Se várias pessoas fazem a mesma pergunta, Onde uma mesma consulta gera sempre o mesmo resultado, talvez eu consiga reutilizar a resposta ou parte do processamento.

**[03:16]** Reg é diferente. Reg não existe principalmente para reaproveitar respostas. Ele existe para recuperar contexto relevante antes da geração. Em muitos sistemas, inclusive, os dois aparecem juntos. O Reg busca o contexto e o cache evita repetir as etapas quando a mesma pergunta ou o mesmo contexto aparece de novo. Então, o cache não substitui o Reg, mas às vezes o cache evita que você precise acionar o Reg em toda requisição. E agora tem o Fine Tuning. Fine Tuning é um outro tipo de solução. Ele não serve para colocar uma base de conhecimento inteira dentro do modelo toda vez que o documento muda.

**[04:06]** Fine Tuning faz mais sentido quando você quer ajustar comportamento, estilo, formato de resposta ou padrões muito específicos. Por exemplo, responder sempre em um determinado formato, classificar algo de uma forma específica, seguir uma estrutura de saída ou adaptar um modelo a um determinado tipo de tarefa extremamente específica. Se o problema é conhecimento que muda toda semana, Reg normalmente é mais adequado. Se o problema é comportamento repetitivo, formato ou especialização em uma tarefa, Fine Tuning pode fazer mais sentido. E temos também Tool Calling. Tool Calling entra quando a aplicação precisa usar ferramentas. Consultar uma API, buscar um pedido, criar um ticket, cancelar uma assinatura, atualizar um cadastro, chamar um serviço externo.

**[05:00]** Nesse caso, o modelo não deve inventar a resposta. Ele deve chamar uma ferramenta certa, receber o resultado e, então, ajudar a explicar ou conduzir o fluxo. Então, a decisão fica mais clara. Se eu preciso recuperar conhecimento textual, eu penso em Reg. Se eu preciso consultar o estado atual... penso em banco de dados ou API. Se eu penso em executar numa ação, eu penso normalmente numa Tool Calling ou num workflow. Se eu preciso reaproveitar a resposta, eu penso em cache. Se a base cabe inteira no contexto, talvez long context seja suficiente. Se eu preciso mudar o comportamento do modelo, talvez Fine Tuning entre na conversa. O papel do arquiteto não é escolher a tecnologia mais famosa, é entender a natureza do problema.

**[05:48]** O Reggae é uma peça importante, mas ele entra melhor quando existe uma base de conhecimento externa, textual, atualizável e que precisa ser recuperada. Aí no próximo vídeo a gente vai apresentar um projeto desse capítulo e aí a gente vai avançando em relação a tudo isso. Vamos nessa!

---

← [O que RAG não resolve](../m06-rag/fc11-m06-a03-o-que-rag-nao-resolve.md) · [Entendendo o Projeto Prático](../m06-rag/fc11-m06-a05-entendendo-o-projeto-pratico.md) →
