---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Introdução a Engenharia de Prompt"
aula: 3
titulo: "Utilização"
duracao: "02:48"
status: transcrita
conteudo_id: 15942
video_id: "24e8d363-d690-468b-adca-2fa28d6446bf"
temas: []
---

# Utilização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Introdução a Engenharia de Prompt](f430-m02-introducao-a-engenharia-de-prompt.md)

← [O que e prompt engineering](../m02-introducao-a-engenharia-de-prompt/f430-m02-a02-o-que-e-prompt-engineering.md) · [Prompts para documentação](../m02-introducao-a-engenharia-de-prompt/f430-m02-a04-prompts-para-documentacao.md) →

## Resumo da plataforma

### Uso de IA no desenvolvimento
O uso de IA no desenvolvimento não se limita a gerar código sob demanda. Retomando a ideia de prompts com clareza, contexto e intenção, o mesmo princípio se distribui por várias etapas do ciclo de software: pensar, documentar, implementar e revisar. Isso transforma a IA em uma ferramenta de apoio operacional, e não apenas em um autocomplete sofisticado. O ganho real aparece quando o desenvolvedor enxerga onde aplicar a ferramenta, e não apenas como conversar com ela.

### Documentação e design docs
Documentação e design docs formam uma frente central porque registram decisões, restrições, alternativas e objetivos do sistema. Design docs não são um único tipo de documento: eles podem variar de formato conforme o problema, o público e o nível de detalhe exigido. Quando a IA recebe um prompt bem estruturado, ela ajuda a produzir esse tipo de artefato com mais consistência, o que fortalece a documentação como ativo de engenharia do projeto. Essa frente merece destaque porque documentação boa reduz ambiguidade, melhora alinhamento e sustenta manutenção futura.

### Implementação como processo guiado
Implementação, nesse contexto, não significa apenas pedir “gere o código”, mas usar a IA para apoiar o processo de desenvolvimento do software. Isso inclui orientar etapas, organizar decisões e ajudar a conduzir a construção da solução com mais direção. A qualidade do resultado depende de como o prompt delimita o que deve ser feito, em qual contexto técnico e com quais restrições. O valor está menos na geração bruta de código e mais no uso da IA como suporte ao workflow de implementação.

### Code review com IA
Code review com IA é a aplicação do modelo para inspecionar código já produzido e emitir análise técnica sobre ele. Essa revisão pode incluir sugestões de melhoria, identificação de vulnerabilidades e verificação de aderência entre a implementação e a necessidade original do software. Em vez de atuar só como geradora, a IA passa a funcionar como mecanismo de validação e crítica. Isso amplia seu papel no desenvolvimento, porque ela participa também do controle de qualidade da solução.

### Mastermind com IA
Mastermind com IA é o uso do modelo para simular uma discussão entre perspectivas técnicas fortes sobre um mesmo problema. A ideia não é tratar a resposta como verdade final, mas usar a IA para expor argumentos diferentes, tensões de decisão e possíveis caminhos de solução. Esse formato ajuda quando o desenvolvedor precisa “ouvir” raciocínios distintos antes de decidir, como se reunisse especialistas com visões complementares. O benefício está em acelerar análise comparativa sem depender, naquele momento, da presença real de várias pessoas.

### Brainstorming com múltiplas perspectivas
Brainstorming com IA expande a exploração inicial de ideias ao pedir que o modelo proponha alternativas, objeções e abordagens diferentes para um tema. Quando múltiplas perspectivas são simuladas, o desenvolvedor consegue mapear possibilidades antes de escolher uma direção de arquitetura, implementação ou revisão. Isso é útil principalmente em problemas abertos, nos quais ainda não existe uma solução dominante. A IA deixa de ser apenas executora e passa a apoiar a fase de descoberta.

### Infraestrutura e possibilidades adjacentes
Além de documentação, implementação e revisão, a IA também pode apoiar pontos de infraestrutura e outras tarefas recorrentes do dia a dia técnico. O ponto importante não é decorar uma lista fechada de usos, mas organizar mentalmente as frentes principais em que Prompt Engineering gera impacto prático. Esse mapa de possibilidades ajuda a decidir quando vale investir mais contexto e estrutura na instrução. A partir dele, a documentação aparece como o primeiro aprofundamento natural, porque seu efeito se propaga para entendimento, execução e manutenção do projeto.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, a gente acabou falando um pouco sobre o que é Prompting Engineer e a importância disso para os desenvolvedores. E eu acabei falando, dando até exemplos de utilização. Mas aqui eu quero ser um pouquinho mais direto aqui com você em relação a essa utilização e as possibilidades. São muitas essas utilizações, mas existem algumas coisas que realmente fazem a diferença quando você trabalha com prompts de uma forma bem decente, que é a geração de documentação ou design docs, e quando a gente fala em design docs a gente tem estilos diferentes de documento, a implementação, ou seja, o processo que você vai utilizar para desenvolver em si o software, e também você tem a parte de code review, onde você analisa aquele código que foi desenvolvido, dando sugestões, verificando vulnerabilidades, verificando se esse tipo de software está realmente implementando as necessidades pela qual ele foi feito e também você consegue utilizar a sua IA como um mastermind vamos dizer assim, e você vai ver exemplos práticos sobre isso mas imagina que você quer pegar o cérebro de desenvolvedores muito inteligentes e colocar esses caras para discutir sobre um assunto e entender o lado de cada um para que você inclusive tome a sua decisão.

**[01:30]** Então a gente tem esses tipos de possibilidade também. Quando a gente está falando também disso, a gente pode pensar que nós temos pontos de infraestrutura, a gente tem muita coisa que vai nos ajudar no dia a dia, mas sempre tente pensar em seguinte, como que eu uso Prompt Engineer pra IA? Documentação e Design Docs, implementação de software, Code Review, Mastermind, Brainstorming, a gente tem uma série de possibilidades, e eu quero me aprofundar um pouquinho mais nessas possibilidades, pra deixar inclusive mais claro pra você porque simplesmente falando em documentação e design docs parece que, óbvio mas não pessoal, vocês vão começar a entender que ao longo da sua jornada com o IA, documentação é um ativo muito grande pro seu projeto, então uma vez que você consegue dominar técnicas de prompt pra gerar a documentação, isso muda completamente o jogo então, vamos falar especificamente aqui sobre documentação e design docs, tá?

**[02:37]** pra esse vídeo não ficar muito grande, eu vou cortá-lo e depois a gente fala especificamente desse assunto, fechou? então vamos nessa, até o nosso próximo vídeo

---

← [O que e prompt engineering](../m02-introducao-a-engenharia-de-prompt/f430-m02-a02-o-que-e-prompt-engineering.md) · [Prompts para documentação](../m02-introducao-a-engenharia-de-prompt/f430-m02-a04-prompts-para-documentacao.md) →
