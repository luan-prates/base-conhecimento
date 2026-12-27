---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Documentação na era da IA"
aula: 5
titulo: "PRDs de Alto Nivel"
duracao: "02:49"
status: transcrita
conteudo_id: 16968
video_id: "80e247d1-9f03-4916-a78e-455042f7495d"
temas: []
---

# PRDs de Alto Nivel

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Documentação na era da IA](fc07-m03-documentacao-na-era-da-ia.md)

← [Seções de um PRD](../m03-documentacao-na-era-da-ia/fc07-m03-a04-secoes-de-um-prd.md) · [PRDs de Feature e casos de uso](../m03-documentacao-na-era-da-ia/fc07-m03-a06-prds-de-feature-e-casos-de-uso.md) →

## Resumo da plataforma

### PRD de alto nível como artefato macro
Um PRD de alto nível é o recorte mais amplo da documentação de produto. Ele não entra no detalhamento operacional de uma feature; sua função é enquadrar a iniciativa como produto, deixando explícito o contexto macro que orienta decisões posteriores. Esse documento ganha valor sobretudo em projetos grandes, nos quais várias decisões dependem de uma visão comum antes da decomposição em módulos, EPICs ou features. Sem esse enquadramento, o time pode até executar entregas, mas continua sem clareza sobre o que está construindo como produto.

### Perguntas estratégicas como estrutura do documento
O nível alto do PRD pode ser entendido como um conjunto de perguntas que o produto precisa responder. Entre elas estão: por que o produto existe, o que se quer alcançar, o que será entregue e o que ficará fora, para quem se constrói, qual problema é resolvido, como os objetivos serão perseguidos, quais capacidades gerais o produto deve ter, como o sucesso será reconhecido, o que pode dar errado, qual roadmap orienta a evolução, quem participa e como tudo isso se conecta à estratégia da empresa. Essas perguntas não são um questionário solto; elas funcionam como uma estrutura de raciocínio para consolidar visão, direção e critérios de decisão.

### Caráter estratégico do nível alto
Muitas perguntas desse tipo são estratégicas porque antecedem a implementação e, em vários casos, nem nascem no time de desenvolvimento. Parte delas pode vir de decisões top-down, definidas por liderança, diretoria ou pela estratégia mais ampla da empresa. Isso não torna o documento menos útil para desenvolvedores; ao contrário, torna explícitas premissas que normalmente chegariam apenas de forma implícita. Quando esse contexto não é registrado, a execução técnica passa a depender de interpretação parcial.

### Conexão entre produto e estratégia da empresa
No PRD macro, o produto não aparece como um item isolado, mas como uma resposta a uma direção maior da empresa. A pergunta relevante não é apenas “o que vamos construir”, mas “por que isso merece existir dentro desta organização agora”. Essa conexão ajuda a justificar prioridade, investimento e trade-offs, além de dar sentido a objetivos, riscos e métricas já conhecidos. Um produto sem esse vínculo pode parecer coerente localmente e ainda assim estar desalinhado com a estratégia global.

### Roadmap e papéis como enquadramento macro
Roadmap e definição de papéis entram no PRD de alto nível porque o documento precisa mostrar como a iniciativa se organiza no tempo e quem participa dela. O roadmap, nesse contexto, não é cronograma detalhado de execução, mas uma visão de evolução do projeto em etapas ou direções. Já os papéis tornam explícito quem influencia, decide, valida ou executa partes da iniciativa, o que reduz ambiguidade organizacional. Esse enquadramento é macro porque prepara coordenação e alinhamento, não especificação técnica.

### Clareza como critério de qualidade do PRD macro
Se as perguntas centrais do PRD de alto nível não podem ser respondidas, o problema não é apenas documental; é falta de clareza sobre o próprio projeto. Retomando o uso de PRD para IA, esse ponto é ainda mais importante porque o modelo depende desse contexto para interpretar corretamente a iniciativa antes de qualquer design doc. Um documento macro bem formulado reduz inferência implícita e melhora a qualidade das decisões derivadas. O próximo passo natural é descer desse enquadramento estratégico para o nível em que uma feature específica passa a exigir seu próprio contexto.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, como a gente está falando de PRD, eu tenho que deixar muito claro para você, de uma forma bem honesta, que a gente sempre pode ter, e eu não estou dizendo que o seu projeto precisa disso, mas entenda que existe um PRD de mais alto nível. Ou seja, ele dá uma contextualização macro de um projeto. Então, no final das contas, o PRD, para um projeto grande, ele é um artefato extremamente importante, pois ele vai responder algumas perguntas, tá? E normalmente, com essas perguntas, você vai perceber que essas respostas dessas perguntas tendem a cair muito bem naquela sessão naquelas sessões de um PRD que eu acabei de passar. Então, vamos lá. Por que esse produto existe? O que a gente quer alcançar com esse produto? O que esse projeto vai entregar e o que ele não vai entregar? Para quem a gente está construindo isso? Qual o problema que esse produto resolve e por que ele é importante?

**[01:06]** Como a gente pretende alcançar esses objetivos? O que o produto deve ser capaz de fazer em linhas gerais? Como a gente sabe se o produto deu certo? O que pode dar errado e como a gente vai lidar com isso? Qual é o roadmap que a gente vai ter desse projeto? Quem está envolvido e qual é o papel de cada um? E como esse produto se conecta à estratégia da empresa? Então, se você perceber, pessoal, quando a gente está pensando em produto, naquilo que você vai desenvolver, se você pensar muito bem, todas essas perguntas fazem muito sentido, tá? E perceba que muitas dessas perguntas acabam sendo extremamente estratégicas, inclusive, e que muitas vezes não tem nem um pouco a ver ou que você nem tem a opção de discutir isso, porque, normalmente, muitas vezes são decisões top-down, ou seja, bem uma decisão lá de diretoria, e às vezes você é um desenvolvedor que simplesmente caiu no seu colo um determinado produto para você desenvolver. Mas, se você olhar e realmente prestar bem atenção nessas perguntas, você realmente vai ver que elas fazem sentido, e se você não conseguir responder, é porque realmente você não tem uma clareza do que o seu projeto deve fazer.

**[02:28]** Então, essa é a ideia de um PRD de alto nível. E dá canseira, às vezes, só de olhar para isso e falar, nossa, será que eu vou ter que desenvolver isso? E aí eu vou falar, calma, meu querido amigo e amiga, porque tem uma outra coisa aqui que eu preciso te mostrar e que vai fazer mais sentido ainda para você.

---

← [Seções de um PRD](../m03-documentacao-na-era-da-ia/fc07-m03-a04-secoes-de-um-prd.md) · [PRDs de Feature e casos de uso](../m03-documentacao-na-era-da-ia/fc07-m03-a06-prds-de-feature-e-casos-de-uso.md) →
