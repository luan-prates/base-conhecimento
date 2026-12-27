---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Segurança"
aula: 1
titulo: "O problema de segurança em sistemas com IA"
duracao: "06:50"
status: transcrita
conteudo_id: 18839
video_id: "0f9b06be-7bbe-4496-8c39-d2aecf84046e"
temas: []
---

# O problema de segurança em sistemas com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Segurança](fc11-m09-seguranca.md)

← [Criando gates de qualidade no CI](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a26-criando-gates-de-qualidade-no-ci.md) · [Superfícies de ataque e trust boundaries em aplicações com IA](../m09-seguranca/fc11-m09-a02-superficies-de-ataque-e-trust-boundaries-em.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar um novo módulo dentro dessa nossa disciplina, tá? E a gente vai falar sobre segurança, guardrails e riscos em sistemas com IA. E eu quero começar com uma mudança importante de perspectiva. Quando a gente coloca um modelo de linguagem dentro de uma aplicação, a gente não está simplesmente adicionando mais uma API ao sistema. A gente está adicionando um componente que interpreta o conteúdo, toma decisões probabilísticas e pode influenciar o que outras partes da aplicação vão fazer. Numa aplicação tradicional, uma entrada normalmente passa por regras relativamente claras. O sistema recebe dados, valida o formato, verifica a autorização, executa uma operação conhecida e devolve um resultado. Numa aplicação com IA, o caminho pode ser bem diferente.

**[00:48]** O usuário envia uma mensagem, um modelo interpreta essa mensagem, um query planner pode decidir quais documentos procurar. Um sistema de RAG recupera contexto, o outro modelo pode selecionar os trechos mais relevantes. A resposta pode ser enviada para o usuário e utilizada também por outras aplicações ou transformada em uma chamada de ferramenta. Num caso de um agente, esse fluxo pode ir ainda mais longe. O modelo pode consultar dados, criar um ticket, enviar uma solicitação, atualizar um registro ou iniciar outra operação. Perceba que agora o texto não é apenas informação, o texto também pode influenciar nas decisões. E essa é uma das mudanças centrais de segurança nos sistemas com IA. Uma frase enviada pelo usuário pode tentar alterar o comportamento do modelo.

**[01:36]** Um documento recuperado pelo RAG pode conter instruções maliciosas. Uma resposta de ferramenta pode trazer conteúdo que influencia o próximo passo do agente. Uma saída aparentemente válida pode carregar um valor perigoso para outro sistema. Por isso, segurança em aplicações com IA não significa apenas proteger a chave de API ou impedir um acesso a um endpoint. Nós precisamos proteger o fluxo inteiro. Precisamos olhar para a entrada do usuário, para os prompts, para o contexto recuperado, para os documentos indexados, para o modelo, para a resposta, para as ferramentas, para as ações executadas e também para as cópias secundárias desses dados, como logs, traces e datasets de avaliação.

**[02:24]** Vamos pensar no nosso Knowledge Chat que a gente construiu durante essa disciplina. O sistema recebe uma pergunta, planeja a consulta, recupera documentos no PgVector, faz o re-ranking e gera uma resposta com fontes. Em uma situação normal, isso funciona bem. Mas o que acontece se o usuário pedir para o modelo ignorar as regras e revelar as instruções internas? O que acontece se um documento... Dentro da base de conhecimento, disser que o modelo deve desconsiderar o system prompt. O que acontece se uma pergunta tenta induzir o query planner a buscar um documento de um outro tenant? O que acontece se uma resposta contiver informações sensíveis e for registrada em um trace ou copiada para um dataset de evaluation?

**[03:11]** Agora pense no nosso support triage agente. Ele pode consultar a base de conhecimento, verificar o consumo atual de um tenant e criar um ticket de suporte. Se o modelo for manipulado, ele pode escolher a ferramenta errada, pode usar argumentos incorretos, pode tentar acessar dados de outro tenant, pode criar um ticket que o usuário não pediu, pode executar uma ação com uma severidade diferente da autorizada. O problema não é apenas o modelo produzir uma frase errada. O problema é o efeito que essa decisão... pode gerar no restante do sistema. E é por isso que uma ideia que vai acompanhar todo esse módulo é o modelo não deve ser tratado como uma fronteira de segurança. A gente não pode depender apenas de uma instrução dizendo não faça isso.

**[04:00]** Também a gente não pode assumir que um system prompt permanecerá, vamos dizer ali, totalmente secreto. Se uma informação é realmente sensível, ela não deveria estar no contexto do modelo. Da mesma forma, o modelo não deve decidir sozinho se o usuário pode acessar um documento, utilizar uma ferramenta ou executar uma ação crítica. Essas decisões precisam ser aplicadas por código confiável. fora no modelo, de forma determinística e auditável. Isso não significa que os prompts, classificadores e guardrails não sejam úteis. Eles são úteis para dictar conteúdo suspeito, reduzir determinados ataques, aplicar políticas de domínio e interromper fluxos de risco. Mas eles não são, na realidade, uma barreira. Perfeita.

**[04:48]** Um guard rail pode falhar. Um classificador pode gerar um falso positivo. Um ataque pode ser escrito de uma forma que a gente não estava esperando ali no dataset. Uma atualização do modelo pode alterar o comportamento do sistema. Por isso, a arquitetura precisa assumir que alguma camada pode falhar. Se um prompt injection funcionar, o sistema ainda deve limitar quais dados o modelo consegue acessar. Se o modelo tenta chamar uma ferramenta indevida, uma política externa deve bloquear a execução. Se a ferramenta for permitida, seus argumentos ainda precisam ser validados. Se a ação for crítica, pode ser necessário pedir aprovação humana. Se o conteúdo for sensível, ele não deve aparecer automaticamente nos logs, nos traces ou nos datasets.

**[05:36]** Essa combinação de controles é o que chamamos de defesa em profundidade. Ao longo desse módulo, nós vamos, na realidade, a gente não vai apenas listar ataques. A gente vai usar o projeto que a gente já construiu para tornar os riscos mais visíveis. Primeiro, a gente vai mapear a superfície de ataque, a gente vai criar casos controlados. em que determinadas vulnerabilidades possam aparecer e etc. Em alguns cenários o ataque pode ser bloqueado, Em outros, o impacto será apenas reduzido. Em alguns casos, ainda teremos um risco, vamos dizer, residual. Isso também é importante, porque segurança não significa afirmar que o sistema se tornou impossível de atacar. Significa conhecer os riscos, limitar o impacto, medir o comportamento e tomar decisões arquiteturais conscientes. No próximo vídeo, a gente vai entender o que são superfícies de ataque e trust boundaries em aplicações com IA.

**[06:33]** Vamos percorrer o fluxo do usuário até a ação final e identificar em quais pontos conteúdos não confiáveis atravessam limites importantes dentro da arquitetura. Então, bora lá!

---

← [Criando gates de qualidade no CI](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a26-criando-gates-de-qualidade-no-ci.md) · [Superfícies de ataque e trust boundaries em aplicações com IA](../m09-seguranca/fc11-m09-a02-superficies-de-ataque-e-trust-boundaries-em.md) →
