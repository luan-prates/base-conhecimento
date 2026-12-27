---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 2
titulo: "Prompts para produtividade em equipe"
duracao: "04:43"
status: transcrita
conteudo_id: 16715
video_id: "c8b4920d-eb63-46bd-8c37-15a88056486f"
temas: []
---

# Prompts para produtividade em equipe

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Versionamento de prompts](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a01-versionamento-de-prompts.md) · [Gestão e controle de versão](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a03-gestao-e-controle-de-versao.md) →

## Resumo da plataforma

### Prompt de produtividade em contexto individual e de equipe
Prompts de produtividade mudam de natureza quando deixam de ser um recurso pessoal e passam a ser compartilhados por um time. Retomando a distinção já estabelecida entre uso pessoal e uso colaborativo, o ponto novo aqui é que a forma de evoluir o prompt também muda: em vez de ajustes isolados, surge um processo iterativo com múltiplos desenvolvedores testando, comparando resultados e refinando o texto. Esse movimento existe porque o valor do prompt não está só na primeira versão, mas na capacidade de melhorar com uso recorrente.

### Prompt como software em fluxo colaborativo
Conforme definido anteriormente, tratar prompt como software implica aplicar práticas de engenharia ao seu ciclo de mudança. Em equipe, isso se traduz em usar Git para registrar versões, abrir pull requests para propor alterações e submeter o prompt a code review antes de consolidá-lo como referência comum do time. O objetivo não é burocratizar texto, mas criar rastreabilidade, discussão técnica e um mecanismo claro para decidir qual versão passa a ser a principal.

### Testes coletivos e iteração entre desenvolvedores
O refinamento de um prompt de equipe raramente vem de uma única pessoa impondo uma solução final. Cada desenvolvedor executa testes próprios, tenta extrair respostas melhores para o mesmo objetivo e contribui com observações que ajudam a ajustar instruções, contexto e formato esperado. Esse processo é iterativo porque a qualidade do prompt emerge da comparação entre tentativas, não de uma definição inicial estática.

### Variação do prompt conforme o modelo
Um mesmo prompt pode se comportar de forma diferente dependendo do modelo utilizado. Isso significa que a evolução do prompt não depende apenas do texto em si, mas também do ambiente de execução, o que afeta testes, revisão e critérios de aceitação. Em termos práticos, um prompt considerado bom em um modelo pode exigir adaptações em outro, e o time precisa registrar essa dependência ao discutir mudanças.

### Subjetividade na avaliação de prompts de produtividade
A avaliação de prompts de produtividade tende a ser mais subjetiva do que a de prompts usados em sistemas com critérios funcionais mais estáveis. Como o trabalho costuma envolver várias iterações e raramente acontece em modo one shot, nem sempre existe uma métrica objetiva simples que determine qual versão é melhor. O julgamento passa a incluir utilidade percebida, qualidade da assistência ao desenvolvimento e consistência dos resultados ao longo do uso.

### Limites dos testes e papel da evaluation
Testar prompts de produtividade continua sendo necessário, mas esses testes nem sempre produzem um veredito binário como em software tradicional. O time pode comparar versões, observar eficiência, clareza e aderência ao objetivo, porém parte da decisão ainda depende de interpretação humana. Existem abordagens de evaluation para tornar essa análise mais disciplinada, inclusive em cenários de desenvolvimento, mas elas entram como apoio à decisão, não como substituição completa do julgamento técnico.

### Aplicação prática do fluxo de equipe
Quando o time decide alterar um prompt compartilhado, o fluxo recomendado é simples: editar a proposta, versionar a mudança, abrir uma pull request, pedir que outros desenvolvedores testem e consolidar feedback em code review. Se a nova versão for aceita, ela se torna o prompt principal usado pela equipe a partir daquele ponto. Essa rotina conecta teoria e prática: o prompt continua sendo texto, mas passa a evoluir com o mesmo controle colaborativo aplicado a outros artefatos de software.

### Próxima camada de organização
Esse fluxo colaborativo resolve governança de mudança antes de resolver organização física. A próxima etapa é transformar essa disciplina em estrutura concreta de armazenamento, organização e manutenção dos prompts compartilhados. Em outras palavras, primeiro se define como o time decide e revisa mudanças; depois se define onde e como esses prompts ficam organizados.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu que existem duas categorias claras na utilização de prompt, vamos falar agora sobre prompt para produtividade, pesquisa e exploração, muito do que a gente já falou aqui, mas, novamente, a gente tem que tratar o prompt como software, e aí, nesse caso, nós também temos que definir duas coisas. Se esse prompt é pra você, vamos dizer, ou seja, você como desenvolvedor, que vai estar só na sua máquina que você vai usar no seu dia-a-dia, tá? Ou se esse prompt, ele vai ser pra sua equipe, tá? E o porquê que eu tô colocando isso? Porque isso muda completamente a forma de como que você vai trabalhar. Por quê? Se você está trabalhando em equipe, esse processo normalmente vai ser mais iterativo. Raramente, apenas um desenvolvedor vai falar, olha, esses são os prompts que vocês têm que utilizar, e acabou. Por quê? Porque diversos desenvolvedores interagindo, cada um fazendo seus próprios testes, tentando tirar o que é melhor daquele tipo de prompt, vai fazer com que a equipe vá conseguindo azeitar e cada vez deixar esse prompt melhorado. E é importante você saber sempre, pessoal, o prompt vai sempre evoluir e ele pode ter variações de acordo com o modelo que você utiliza, tá? Então, de caro, o que eu trago aqui pra você é o seguinte, o seu prompt, você tem que entendê-lo como um software, tá? Como um software, nós desenvolvedores, na real mesmo, pessoal, recomendo que você utilize Git e acabou, tá? Eu conversei com muitos desenvolvedores, pessoas que trabalham em grandes empresas, para ver como é que esse pessoal está trabalhando e gerenciando os prompts, tá? E baseado em tudo que eu conversei, nas pessoas que eu acabei conversando e que eu tenho muito como referência, eu acabei meio que compilando uma forma de como que eles trabalham e estou gerando aqui para você uma sugestão. Então, não estou dizendo que o que eu estou colocando aqui é a verdade absoluta, porque cada time trabalha de formas diferentes, cada desenvolvedor também trabalha de forma diferente, tá?

**[02:07]** Então, primeira coisa, tratar o Prompt como software, entender que ele precisa de controle de versão, entender que esse cara precisa ser testado pelo pessoal da sua equipe, vocês conseguem discutir e, em cima disso, se você quiser fazer alguma coisa, faz uma pull request, pega outros desenvolvedores para testarem. Eles podem fazer um code review e daí vai para a produção. Ou seja, é o Prompt principal que todo mundo está trabalhando a partir dali, tá? Agora, esse code review, esses testes, como que eles acontecem, tá? Dependendo do prompt, isso é algo extremamente subjetivo, porque às vezes você vai utilizar um prompt que vai fazer com que, ainda assim, você vai ter várias e várias iterações dentro do seu software, tá? Então, o que eu quero deixar claro aqui para você é que muito disso é subjetivo, por mais que você queira colocar diversos tipos de métrica. Inclusive, depois, ainda nessa disciplina, a gente vai falar de algo extremamente importante, que é exatamente a evaluation, entender como que eu consigo medir o quão eficiente um prompt é.

**[03:14]** Mas eu já consigo deixar claro aqui para você o seguinte. Prompts que você vai utilizar para produtividade, raramente você vai conseguir avaliá-los de uma forma tão mais objetiva do que prompts que você utiliza em outros sistemas, principalmente porque esses nossos prompts têm diversas iterações. O software, o programa saindo e desenvolvendo, raramente a gente vai trabalhar com one shot, e já ter o software todo pronto. Então, a minha ideia aqui é que você entenda isso aí como algo mais subjetivo. Por outro lado, como eu disse, existem formas de você conseguir fazer evaluation, inclusive do seu prompt para desenvolvimento.

**[04:01]** E isso aí a gente vai falar depois. Tem um artigo muito bacana que saiu mostrando como eles fizeram isso, o próprio pessoal da LengChain, e daí a gente consegue avançar nesse assunto. Mas, de forma geral aqui, pense no seu prompt de uma forma que isso seja um software onde várias pessoas vão testar. Em seguida, aqui, eu vou trazer para você como que eu trabalho nos dias de hoje. Para mim, funciona muito bem. Você pode ter as suas preferências, mas, de forma geral, só para esse vídeo não ficar muito grande, eu vou cortá-lo aqui. Daí, a gente vai falar sobre como armazenar, como organizar tudo isso.

---

← [Versionamento de prompts](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a01-versionamento-de-prompts.md) · [Gestão e controle de versão](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a03-gestao-e-controle-de-versao.md) →
