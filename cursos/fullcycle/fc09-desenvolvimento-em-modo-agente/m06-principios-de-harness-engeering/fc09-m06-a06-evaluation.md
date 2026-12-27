---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 6
titulo: "Evaluation"
duracao: "04:45"
status: transcrita
conteudo_id: 17890
video_id: "85d267a2-28d8-4c76-ab39-56373cb549a3"
temas: []
---

# Evaluation

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Guardrails e enforcements mecânicos](../m06-principios-de-harness-engeering/fc09-m06-a05-guardrails-e-enforcements-mecanicos.md) · [Criterios de qualidade e rubrics](../m06-principios-de-harness-engeering/fc09-m06-a07-criterios-de-qualidade-e-rubrics.md) →

## Resumo da plataforma

### Avaliação como mecanismo de controle de qualidade
Avaliação é o processo que mede se a saída produzida por agentes realmente atende ao padrão esperado de qualidade. Em desenvolvimento com IA, esse processo deixa de ser opcional porque a velocidade de geração de código cresce mais rápido do que a capacidade humana de revisar tudo manualmente. Sem um mecanismo explícito de verificação, o sistema apenas produz mais artefatos, PRs e mudanças, mas sem garantia proporcional de correção.

### Agentes não são bons autoavaliadores
Um agente tende a superestimar a qualidade do próprio trabalho, o que torna a autoavaliação estruturalmente fraca como critério principal de aceite. Esse comportamento aparece como otimismo patológico: mesmo quando a entrega é ruim, o agente pode descrevê-la como correta ou até elogiá-la. Por isso, a avaliação confiável exige separação entre quem gera e quem julga.

### O gargalo muda da implementação para a revisão
Quando o throughput de código aumenta, o problema central deixa de ser escrever software e passa a ser verificar software. Retomando a discussão sobre harness e processo, o custo operacional migra para revisão, testes e validação, porque poucas pessoas não conseguem inspecionar manualmente um volume grande de PRs com milhares de linhas. O resultado é um pipeline em que a produção acelera, mas a confiança não acompanha no mesmo ritmo.

### LLM como juiz e humano como instância de escalonamento
O uso de LLM como juiz adiciona uma camada de verificação automatizada antes da intervenção humana. Isso não elimina revisão humana; apenas desloca os humanos para os casos em que o impacto é maior e o erro custa mais caro. A função do avaliador automatizado é filtrar o volume trivial e deixar para pessoas as decisões que exigem julgamento arquitetural, de produto ou de risco.

### Avaliação exige datasets e processos explícitos
Em sistemas com IA, avaliar não significa apenas ler código e aprovar PR. É necessário manter datasets, critérios, contratos de saída e rotinas de verificação que permitam comparar o resultado produzido com expectativas observáveis. Esse trabalho é custoso, mas sem ele a operação depende de impressões subjetivas e perde repetibilidade.

### Agente revisando agente
Retomando o uso de contratos e artefatos já estabelecido, a revisão mais confiável ocorre quando um segundo agente, em outra sessão, avalia a saída do primeiro com base em critérios definidos. A separação de sessão reduz o risco de o mesmo contexto justificar os próprios erros e aumenta a independência do julgamento. O ponto central não é apenas usar dois agentes, mas garantir que o avaliador opere com um contrato claro de verificação.

### Onde a revisão humana agrega mais valor
A intervenção humana deve se concentrar em mudanças que alteram o rumo do sistema: novas camadas, abstrações, fluxos, dependências, segurança, autenticação, permissões e decisões de produto. Nesses casos, o problema não é só saber se o código funciona, mas se a direção escolhida é a correta. Já PRs simples, como mudanças triviais ou CRUDs sem peso arquitetural, tendem a migrar para fluxos predominantemente automatizados.

### O papel arquitetural do desenvolvedor
Quanto mais a implementação é automatizada, mais o desenvolvedor precisa atuar como arquiteto e operador do harness. Julgar qualidade, definir fronteiras de revisão, explicitar decisões arquiteturais e organizar o processo de avaliação passam a ser competências centrais. A vantagem competitiva deixa de estar apenas em escrever código manualmente e passa a estar em estruturar um sistema no qual a IA produz rápido sem comprometer a confiabilidade.

## Transcrição

**[00:01]** Bom, pessoal, agora a gente entra num ponto extremamente importante que é avaliação, que é a forma de como a gente pode medir a qualidade daquilo que está sendo feito. Então, a primeira coisa que a gente tem que se ligar é que os agentes não se avaliam bem. Muitas vezes também o time não dá vazão para conseguir avaliar tão rapidamente aquilo que foi feito. Então, vamos falar um pouquinho sobre isso. Olha só o que a Anthropic falou. Os agentes são otimistas patológicos. O agente generator, que é um agente que eles criaram para fazer o desenvolvimento do software, quando ele se avaliou, ele fez até elogio para ele mesmo, mesmo quando a qualidade do trabalho era ruim. O pessoal da OpenAI falou, conforme o throughput de código aumentou, a capacidade humana de testes, vamos dizer assim, virou o gargalo.

**[00:57]** Eles estavam ali com 3,5 PRs por engenheiro por dia numa equipe de 7 pessoas. Ou seja, imagina você tendo o código em cima do código sendo gerado e você vai tendo um monte de PR para revisar com milhares de linhas de código para pouca gente. Então, o que acontece? A avaliação ou verificação daquilo que foi feito é tão importante, tanto no lado... onde você utiliza o próprio LLM como um juiz para verificar se aquilo que foi feito está correto, mas também ele entra no lado humano quando nós temos que fazer a revisão. Então, avaliação é um processo que é uma grande dor, e não só na hora que a gente está codificando, na hora que você está desenvolvendo agentes em plataformas, sistemas que usam IA. Você vai ter que ter datasets, você vai ter que ter os seus processos de avaliação e etc.

**[01:56]** E isso aí dá um trabalho danado. Então, é importante que você tenha o quê? Um processo de avaliação do trabalho. Ou seja, você pode ter agentes revisando agentes, com humanos entrando apenas em decisões críticas, como... Novas decisões arquiteturais com novas camadas, abstrações, fluxo, dependência. A gente pode ter ali critérios e mudanças referentes à segurança, autenticação, permissão, coisas sensíveis ou até mesmo mudança de produto. Então, como que as coisas estão tendendo hoje em dia? As tarefas mais triviais e as coisas de features que estão sendo desenvolvidas, mas que elas não têm aquele peso arquitetural que não vai mudar o rumo do projeto.

**[02:47]** Normalmente, isso já está sendo feito como? Agente revisando agente. Ou seja, é um outro processo e não é o próprio agente que se avalia. É um outro agente, numa outra sessão, que através de um contrato acaba avaliando o outro agente. Agora, os humanos vão entrar na onde? Decisão mais crítica. Cada dia você vai ver menos PR sendo validada por humano. Mas, obviamente, a gente vai validar e continuar validando muita coisa. Mas normalmente a gente vai caindo para camadas mais sensíveis e não ficar validando necessariamente uma PR de um CRUD extremamente simples. Isso é um ponto polêmico, porque a gente vai depender completamente da IA, sair fazendo o código, corrigindo, colocando em produção.

**[03:38]** Na realidade, isso, na minha opinião, Pelo menos na hora que eu estou gravando esse vídeo, é só uma questão de tempo. A gente já está vendo isso acontecer agora, mas cada vez vai ficar mais comum. Cada vez mais, todo desenvolvedor hoje tem que ser um arquiteto de software, pelo menos para que ele consiga o quê? Julgar bem um trabalho, fazer bem uma PR e conseguir... organizar toda essa arquitetura, organizar toda essa parte de harness para que a IA faça o trabalho dela bem feito e que na maioria das vezes, se a gente conseguir domar bem ela, conseguir trazer as direções, as decisões arquiteturais, ela provavelmente vai codificar muito, mas muito melhor e muito mais rápido que a gente. Então, esse é o grande ponto.

**[04:26]** Nós temos que conseguir criar mecanismos para fazer com que o agente consiga avaliar muito bem o agente e nós consigamos também ter uma certeza clara de onde a gente tem que entrar e quais são os pontos mais sensíveis na hora que a gente vai ter que desenvolver o nosso software.

---

← [Guardrails e enforcements mecânicos](../m06-principios-de-harness-engeering/fc09-m06-a05-guardrails-e-enforcements-mecanicos.md) · [Criterios de qualidade e rubrics](../m06-principios-de-harness-engeering/fc09-m06-a07-criterios-de-qualidade-e-rubrics.md) →
