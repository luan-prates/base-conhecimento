---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Devops e SRE"
aula: 1
titulo: "DevOps e SRE"
duracao: "01:14"
status: transcrita
conteudo_id: 15400
video_id: "932b448d-9bf3-4cfc-9806-54604fb3267d"
temas: []
---

# DevOps e SRE

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Devops e SRE](fc02-m05-devops-e-sre.md)

← [Próximo passo](../m04-comunicacao-e-resiliencia/fc02-m04-a08-proximo-passo.md) · [Contexto e antagonismo](../m05-devops-e-sre/fc02-m05-a02-contexto-e-antagonismo.md) →

## Resumo da plataforma

### DevOps

DevOps é uma abordagem que reduz a separação entre desenvolvimento e operações para permitir que software evolua continuamente sem perder capacidade de operar com estabilidade. Seu foco central não é uma ferramenta específica, mas a criação de fluxo, colaboração e responsabilidade compartilhada sobre entrega e operação. Essa abordagem existe porque mudanças frequentes geram atrito quando quem desenvolve e quem opera trabalham com objetivos isolados. Quando DevOps é bem aplicado, deploy, feedback, operação e correção deixam de ser etapas desconectadas e passam a compor um ciclo contínuo.

### SRE

SRE, ou Site Reliability Engineering, é uma disciplina orientada à confiabilidade do serviço, tratada de forma explícita e mensurável. Em vez de definir sucesso apenas por velocidade de entrega, SRE introduz a necessidade de operar sistemas com metas objetivas de estabilidade e qualidade percebida. Seu valor está em transformar confiabilidade em engenharia, usando automação, critérios operacionais e indicadores para decidir quando acelerar mudanças e quando conter risco. Isso torna a operação menos reativa e mais baseada em evidência.

### Diferença entre DevOps e SRE

DevOps e SRE não são sinônimos, embora atuem sobre o mesmo problema de fundo: mudar rápido sem comprometer a operação. DevOps funciona como uma filosofia organizacional e cultural de colaboração entre desenvolvimento e operações, enquanto SRE representa uma implementação mais estruturada e orientada à confiabilidade mensurável. A distinção importa porque evita reduzir DevOps a um conjunto de ferramentas ou tratar SRE apenas como um novo nome para operações. Um enfatiza o alinhamento de fluxo e responsabilidade; o outro institucionaliza práticas de engenharia para sustentar níveis de serviço.

### Práticas como consequência, não definição

Automação, pipelines, monitoramento, gestão de incidentes e outras práticas comuns dessas áreas não definem, por si só, nem DevOps nem SRE. Elas são manifestações concretas de princípios mais profundos: colaboração, redução de atrito operacional, repetibilidade e controle de confiabilidade. Essa distinção evita um erro frequente em equipes técnicas: adotar ferramentas modernas e concluir que a transformação conceitual já aconteceu. Sem mudança de responsabilidade compartilhada e sem critérios claros de estabilidade, a prática vira apenas ritual técnico.

### Colaboração entre mudança contínua e estabilidade operacional

O cenário central é o de um sistema que precisa receber mudanças frequentes por pressão de negócio, mas não pode perder disponibilidade, previsibilidade nem confiança operacional. Essa tensão existe porque cada alteração introduz risco, enquanto a ausência de mudança compromete evolução do produto e resposta ao mercado. DevOps e SRE surgem como respostas complementares a esse conflito: um reorganiza a forma de trabalhar entre times, e o outro aprofunda a engenharia da confiabilidade. Colaboração, automação, estabilidade e métricas passam a ser elementos estruturais, não acessórios.

## Transcrição

**[00:00]** Bom pessoal, agora a gente está num outro capítulo, né? DevOps DSRE aqui para a Full Cycle Tech Week for Seniors. E uma das coisas mais bacanas do que você vai aprender aqui hoje para que você fique preparado para o nosso evento é sobre um assunto que às vezes ele acaba sendo até mesmo um pouco mal compreendido. Inclusive por pessoas que já têm até bastante experiência na área e acabam tendo uma percepção um pouco errada. E esse tema é o famoso DevOps e também SRE. Então, nesse capítulo, o que a gente vai aprender? Entender realmente a essência do DevOps, entender realmente a essência do SRE, qual a diferença entre DevOps e SRE e eu vou trazer alguns exemplos aqui de práticas que normalmente são utilizadas aqui nessas áreas, fechou?

**[00:57]** Então vamos nessa porque tem bastante coisa legal para a gente falar, mas lembrando sempre, tudo isso aqui é apenas uma base, é a ponta do iceberg, porque a gente vai ter um nível de aprofundamento muito maior aí no evento. Então, vamos nessa, galera.

---

← [Próximo passo](../m04-comunicacao-e-resiliencia/fc02-m04-a08-proximo-passo.md) · [Contexto e antagonismo](../m05-devops-e-sre/fc02-m05-a02-contexto-e-antagonismo.md) →
