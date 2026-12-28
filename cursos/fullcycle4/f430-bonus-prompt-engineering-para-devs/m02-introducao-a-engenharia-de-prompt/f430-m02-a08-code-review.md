---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Introdução a Engenharia de Prompt"
aula: 8
titulo: "Code Review"
duracao: "03:22"
status: transcrita
conteudo_id: 15947
video_id: "45cc72a2-aa2e-4287-b9f6-afeda57b91ae"
temas: []
---

# Code Review

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Introdução a Engenharia de Prompt](f430-m02-introducao-a-engenharia-de-prompt.md)

← [Gerador de contexto](../m02-introducao-a-engenharia-de-prompt/f430-m02-a07-gerador-de-contexto.md) · [Introdução aos tipos de prompts](../m03-prompts-comumente-utilizados/f430-m03-a01-introducao-aos-tipos-de-prompts.md) →

## Resumo da plataforma

### Personalização de Code Review por prompt
Code Review com IA não precisa ficar preso a um checklist genérico. O prompt pode incorporar as regras da empresa, as preferências do time e até o estilo de revisão de um desenvolvedor específico, transformando critérios implícitos em instruções explícitas. Isso torna a revisão mais previsível, repetível e alinhada ao contexto real do projeto. A consequência prática é que a IA deixa de revisar “código em abstrato” e passa a revisar segundo um padrão definido.

### Verificação de aderência entre código, documentação e pull request
Retomando o workflow guiado por contexto e documentação, a revisão pode validar se a implementação realmente corresponde ao que foi pedido. Esse tipo de checagem compara código, documentação e descrição da pull request para detectar discrepâncias entre intenção e entrega. O foco deixa de ser apenas “o código funciona?” e passa a incluir “o código implementa exatamente o combinado?”. Isso é especialmente útil quando a mudança parece correta tecnicamente, mas resolve um problema diferente do especificado.

### Validação de funcionalidades implementadas
A revisão orientada por prompts também pode verificar cobertura funcional, isto é, se todas as features previstas foram de fato implementadas. Em vez de confiar apenas na leitura manual ou na confiança de que a IA gerou tudo corretamente, o review pode pedir uma conferência explícita entre requisitos e comportamento entregue. Esse uso reduz omissões silenciosas, que são comuns quando parte da implementação parece completa, mas deixa lacunas em fluxos, casos de borda ou regras combinadas. O valor está em transformar expectativa funcional em critério verificável.

### Revisão de testes como evidência de cobertura
Lembra do testing orientado por instruções: aqui ele vira critério de revisão, não apenas etapa de implementação. O prompt pode pedir análise de como os testes rodaram, quais cenários cobrem e quais pontos importantes ficaram sem validação. Isso importa porque código gerado com apoio de IA pode parecer plausível sem necessariamente estar protegido por testes compatíveis com o risco da mudança. Revisar testes junto com a implementação aumenta a confiança de que a entrega não só compila, mas também sustenta o comportamento esperado.

### Bug hunting orientado por prompts
Bug hunting em Code Review é o uso deliberado da IA para procurar falhas, em vez de esperar que elas apareçam incidentalmente durante a leitura. O prompt pode direcionar a busca para inconsistências lógicas, casos não tratados, efeitos colaterais, regressões prováveis ou comportamentos divergentes da intenção original. Essa abordagem muda a postura da revisão: em vez de apenas avaliar qualidade superficial, ela passa a atuar como investigação ativa de defeitos. Quanto mais claro o alvo da busca, maior a chance de encontrar problemas relevantes.

### Verificação de documentação e comentários internos
Documentação e comentários internos também entram no escopo da revisão quando a equipe quer consistência entre código e conhecimento registrado. A IA pode conferir se comentários descrevem corretamente o comportamento atual, se a documentação não ficou desatualizada e se o texto da mudança corresponde ao que foi implementado. Esse tipo de revisão evita que o projeto acumule artefatos contraditórios, o que degrada manutenção e onboarding. Como a documentação já foi tratada como ativo de engenharia, o ponto novo aqui é usá-la como critério de conformidade no review.

### Coding standards customizados
Coding standards são regras de padronização aplicadas ao código, como convenções de nomes, organização de arquivos e consistência estrutural. Quando essas regras são expressas em prompt, a revisão pode cobrar padrões específicos do time em vez de depender apenas de convenções genéricas da linguagem. Isso permite verificar nomes de variáveis, classes e arquivos segundo critérios realmente adotados no projeto. O ganho principal é reduzir variação desnecessária e tornar a base mais homogênea.

### Integração com CI/CD
A integração com CI/CD leva a revisão orientada por prompt para a esteira automatizada, onde verificações podem rodar de forma recorrente antes da aprovação ou merge. Nesse cenário, a IA deixa de ser apenas apoio manual e passa a compor um mecanismo operacional de controle de qualidade. O pipeline pode usar prompts para checar aderência, padrões e sinais de falha junto das validações tradicionais. Isso amplia a automação sem limitar a revisão a regras puramente sintáticas.

### Alinhamento com SAST e DAST
SAST e DAST já cobrem classes importantes de análise de segurança, mas operam dentro dos limites das regras e assinaturas que conhecem. Quando combinados com técnicas de prompt, ganham uma camada complementar capaz de revisar contexto, intenção da mudança e possíveis desalinhamentos que ferramentas tradicionais não modelam diretamente. Essa combinação não substitui análise estática ou dinâmica; ela expande o alcance da revisão com critérios semânticos e funcionais. O efeito prático é um processo mais rico, que une automação consolidada com inspeção orientada por contexto.

### Ponte para tipos de prompt
Objetivos diferentes de revisão exigem instruções diferentes. Um prompt para verificar aderência entre PR e implementação não é o mesmo que um prompt para bug hunting, nem o mesmo que um prompt para validar coding standards ou analisar testes. A qualidade do review passa a depender da clareza sobre o que se quer inspecionar e sob quais critérios. Por isso, a evolução natural é tratar tipos de prompt como ferramentas distintas para objetivos distintos de revisão.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou também como que a parte de prompt consegue explorar aqui com a gente pontos de implementação. Da mesma forma, a gente, da forma como nós trabalhamos com prompt engineering, nós também conseguimos usar muita coisa para a parte de Code Review. Cada desenvolvedor tem uma forma de fazer Code Review. Cada empresa, muitas vezes, determina regras de como fazer Code Review. E como que você consegue personalizar essas regras, essa forma de trabalhar de cada desenvolvedor de uma forma extremamente customizada.

**[00:45]** Como que você faz isso? Através de prompt. Isso aí que é muito louco. E o code review, nesses casos, ele abre um leque de coisas pra gente. Por exemplo, muitas vezes a gente vai fazer code review e a gente acaba vendo muito mais apenas o lado técnico. Mas, eu posso fazer um code review verificando se tem alguma discrepância naquele código do que foi pedido pra fazer ou seja, se o que eu documentei é o que eu fiz ou se aquilo que tá na minha pull request reflete o que o código fez ou se todas as funcionalidades foram implementadas ou se elas foram implementadas de uma forma que não foi a combinada. Eu consigo verificar se todas as features foram implementadas.

**[01:32]** Eu consigo verificar se o meu código e como que os testes rodaram, porque, novamente, a gente não pode ser inocente de pedir para a IA gerar código, mas nós não temos certeza que esses códigos cobriram os pontos que nós gostaríamos. Então, eu consigo também em Code Review, com técnicas de prompt, fazer essas validações. Consigo fazer um bug hunting, ou seja, sair buscando bugs no meu Code Review, simplesmente pela utilização de prompts. Documentação, comentários internos, eu consigo verificar isso. E eu consigo, inclusive, inserir isso dentro do meu código. E coding standards, uma das coisas mais importantes é conseguir padronizar a forma como o software é desenvolvido. Nome de variáveis, nome de classes, nome de arquivos, tudo o que a gente quer, a gente consegue padronizar.

**[02:22]** E no Code Review, a gente consegue simplesmente numa esteira de CICD, fazer ele passar e verificar se a gente está ali no coding, seguindo esses standards de codes. É interessante que hoje em dia, hoje em dia, a gente já tem por muito tempo ferramentas de SAST, DAST e tudo mais, agora imagina essas ferramentas alinhadas com o que você pode fazer com técnicas de prompt pra que você consiga fazer todas essas revisões, então isso aí realmente acaba mudando muito o jogo aí pra gente tá? E no próximo vídeo pessoal, a gente vai falar sobre tipos de prompt e suas variações e aí que eu acho que a coisa, ela começa esquentar um pouco mais, porque eu vou começar a materializar ali para você as possibilidades que você tem de trabalhar e iniciar e melhorar os seus prompts ainda hoje para você desenvolver.

**[03:20]** Fechou? Então vamos nessa.

---

← [Gerador de contexto](../m02-introducao-a-engenharia-de-prompt/f430-m02-a07-gerador-de-contexto.md) · [Introdução aos tipos de prompts](../m03-prompts-comumente-utilizados/f430-m03-a01-introducao-aos-tipos-de-prompts.md) →
