---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Design e Arquitetura"
aula: 5
titulo: "Prompt para High Level Design"
duracao: "05:42"
status: transcrita
conteudo_id: 17056
video_id: "bb0beef4-de6a-4634-ab8c-66117d17f3a6"
temas: []
---

# Prompt para High Level Design

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Design e Arquitetura](fc07-m04-design-e-arquitetura.md)

← [Exemplo de um High Level Design Document](../m04-design-e-arquitetura/fc07-m04-a04-exemplo-de-um-high-level-design-document.md) · [Feature Design Doc](../m04-design-e-arquitetura/fc07-m04-a06-feature-design-doc.md) →

## Resumo da plataforma

### Entrevista guiada para gerar um HLD
Um prompt de HLD pode operar como uma entrevista guiada: em vez de pedir um texto livre, ele conduz a coleta de contexto por perguntas estruturadas e transforma as respostas em um draft inicial. Isso reduz o esforço de começar do zero e força a cobertura de seções que costumam ser esquecidas, como riscos, observabilidade e interfaces públicas. O valor não está em automatizar a arquitetura inteira, mas em organizar a extração de contexto técnico de forma repetível.

### PRD e documentos complementares como insumo
Retomando o encadeamento já estabelecido, o PRD entra aqui como insumo para que o HLD não nasça apenas de respostas improvisadas durante a entrevista. Quando o prompt recebe também documentos técnicos, anotações de reunião ou pesquisa prévia, o draft sai mais próximo da realidade do problema e exige menos preenchimento manual. A qualidade do resultado depende menos da eloquência do prompt e mais da densidade do contexto anexado.

### Template reutilizável
Um template reutilizável fixa o formato esperado do documento antes da geração, com seções como contexto, arquitetura geral, componentes, fluxo de requisição, modelo de dados, interfaces públicas, escalabilidade, segurança, observabilidade e riscos. Isso evita que a IA produza texto solto ou reorganize o HLD de maneira inconsistente a cada execução. O template também facilita revisão humana, comparação entre documentos e adaptação ao padrão interno do time.

### Defaults inteligentes no prompt
Defaults inteligentes são valores ou decisões assumidas pelo prompt quando a informação ainda não foi fornecida explicitamente, desde que isso seja feito de forma controlada. Eles existem para reduzir fricção na geração inicial e impedir que o processo pare por falta de detalhes menores. O uso correto desses defaults acelera o draft, mas exige revisão posterior porque uma suposição plausível ainda pode estar errada para a empresa ou para a feature.

### JSON como formato operacional
JSON funciona como formato operacional para o HLD gerado por IA porque transforma seções do documento em uma estrutura previsível e manipulável por ferramentas. Em vez de depender apenas de texto corrido, o time pode validar campos, reaproveitar blocos, versionar estruturas e até alimentar outros fluxos automatizados. O objetivo não é substituir a leitura humana, mas tornar a geração mais consistente e integrável.

### Checagem de consistência entre seções
Checagem de consistência é a etapa em que o prompt verifica se as partes do HLD não se contradizem antes de finalizar o draft. Se a arquitetura geral sugere um componente centralizado, por exemplo, o fluxo principal, os riscos e as preocupações de escalabilidade precisam refletir essa escolha. Essa validação evita documentos formalmente bonitos, mas internamente incoerentes.

### IA como aceleradora, não autora única
A IA acelera a produção do HLD porque ajuda a estruturar perguntas, preencher o esqueleto e expandir partes técnicas recorrentes. Ainda assim, ela não gera sozinha um documento confiável para contextos específicos de empresa, domínio e funcionalidade. O papel humano continua sendo decidir, corrigir, complementar e remover generalizações inadequadas.

### Adaptação ao fluxo de trabalho do time
O prompt não deve ser tratado como peça fixa; ele precisa ser modificado conforme o workflow do time, o tipo de projeto e o nível de documentação já existente. Em alguns contextos, a entrevista será o ponto de partida; em outros, o processo começa com PRD, pesquisa técnica e um template já preenchido parcialmente. Adaptar o prompt ao processo real reduz atrito e aumenta a utilidade do draft gerado.

### Aplicação prática no exemplo de rate limiting
Retomando o HLD de rate limiting já conhecido, a nova camada aqui não é redesenhar a solução, mas reconstruí-la por meio de insumos, perguntas e um esqueleto de documento. O prompt pode pedir objetivos técnicos, componentes, fluxo principal, riscos e preocupações transversais, usando aquele documento como referência estrutural. Com isso, o time passa de escrita manual integral para geração assistida de um primeiro rascunho revisável.

### Workflow operacional de geração
O fluxo mais útil é: reunir insumos, executar a entrevista guiada, gerar o draft no template escolhido, rodar checagem de consistência e revisar manualmente. Esse processo reduz a fricção de começar do zero sem terceirizar o raciocínio arquitetural. O resultado esperado não é um documento final perfeito, mas um draft inicial mais mastigado e mais barato de evoluir.

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente falou sobre high-level design e aqui eu quero trazer para vocês, somente para você conseguir ter uma ideia de como é que funciona um prompt para gerar esse documento. Então, a ideia desse prompt é que ele funciona exatamente como o prompt que aquele PRD faz, mas a ideia aqui é que ele acabe te entrevistando e no final ele vai gerar um documento como esse. Qual é o ponto principal que eu gostaria que você sempre entendesse? Essas entrevistas, esses tipos de prompts vão te ajudar a gerar realmente esse documento. Por outro lado, o que acontece? Às vezes, Eu prefiro não ficar apenas sendo entrevistado pra ir agirar tudo, mas eu, muitas vezes, o que que eu acabo fazendo, e depois eu vou dar algumas dicas pra vocês, tá? Mundo real, como que eu trabalho. Isso não significa que você precisa trabalhar da mesma forma.

**[01:00]** mas normalmente eu pego um PRD, normalmente eu faço uma pesquisa sobre o assunto que eu quero trabalhar, e daí, baseado nisso, eu começo a fazer uma espécie de entrevista dessa, eu tenho o formato do documento que eu quero, e aí eu começo a trabalhar em cima desse formato, em cima desse template, tá? Por quê? Porque aqui não é simplesmente sair cuspindo conteúdo. Basicamente, o conteúdo que é gerado nesse documento é específico da empresa, da funcionalidade que você quer colocar. Então, não necessariamente ela vai conseguir te ajudar em tudo. Ela vai te ajudar em muita coisa, principalmente na parte técnica, porque ela tem conhecimento técnico de forma geral. Mas ela não vai ser responsável por gerar 100% do seu documento. porque são pontos realmente muito peculiares que acabam acontecendo, tá? Mas, basicamente, tem os princípios da entrevista para trabalhar com uma linguagem simples e direta, e aqui, se você perceber, eu tenho regras para coletar informação, ou seja, quais são os objetivos técnicos, a arquitetura geral, os componentes, e aqui eu tenho um processo de entrevista, ou seja, eu faço as principais perguntas que fazem sentido para a gente gerar esse documento.

**[02:13]** O contexto, a arquitetura geral, os componentes, o fluxo de requisição, o modelo de dados, as interfaces públicas, as considerações de escalabilidade, segurança, observabilidade, riscos, ADRs, caso eu queira associar, porque uma ADR pode ser feita tanto na hora de definir um high-level design ou também ela pode ser feita depois que uma decisão já foi tomada e a gente só quer registrar esse camarada aqui. Então, se você entender, essa que é a ideia. E aqui tem estrutura de dados em JSON caso você queira trabalhar. Então tenho os defaults inteligentes, checar a consistência antes de finalizar, e aqui eu tenho um esqueleto de como que ela deve ser gerada, que se você perceber é bem parecido com o que eu acabei mostrando ali pra vocês, eu não adicionei a parte de ADR. E aqui tá pra gente...

**[03:08]** a mensagem inicial do usuário. Agora, até que ponto você deve utilizar isso? Eu acho que vale a pena sim você utilizar, mas, normalmente, eu colocaria mais contexto, dependendo desse prompt, anexando documentos um pouco mais técnicos, documentos, reuniões, ou até mesmo, principalmente, o PRD, porque vai ajudar para que esse documento saia mais mastigado o draft dele do que você ficar respondendo 100% das perguntas a todo momento, tá? Então, o que eu recomendo é, utilize esse prompt ou modifique esse prompt de acordo com o seu fluxo de trabalho, tá? Esse aqui é um prompt que ele vai realmente te ajudar a gerar esse documento, mas normalmente, quando a gente vai criar algo do zero, a gente sempre tem mais fricção. Por isso que...

**[04:02]** vale a pena você ver se você tem algum documento complementar para te ajudar a gerar isso e você conseguir sair fazendo também as correções, tá? Então, dá para a gente fazer isso bastante, eu faço bastante isso. Depois eu vou mostrar para vocês, inclusive, como é que eu faço o meu ponto de pesquisa, a minha Deep Research, como é que eu consigo, inclusive, padronizar os arquivos e as Deep Researches que eu faço, que vão ajudar eu criar o projeto, principalmente quando eu tiver mais dúvidas técnicas e de implementação. Fechou? Então, esse Prompt vai estar disponibilizado aí pra você. Dê uma olhada, teste, modifique, mas o importante que eu quero deixar claro aqui, pessoal, a gente está falando de documento, e normalmente documento específico da sua empresa, Então, por isso que é importante que você atue diretamente para trabalhar, aí ela vai te ajudar. Uma das coisas que eu acho que é mais útil nesse prompt e coisas desse tipo é dar, pelo menos para vocês, o esqueleto de como que fica o documento, tá? Então, baseado também no documento do Rate Limiting, eu acho que acaba sendo um exemplo bom que você pode utilizar como base falando que você quer um documento seguindo aquele esqueleto ou essas sessões que eu acabei colocando aqui pra gente, tá? Então, eu queria que vocês levassem isso aí em conta em relação a esse documento. Fechou? Então é isso, a gente vai pra um próximo documento. Esse documento, na minha opinião, é um dos mais importantes pra quem é desenvolvedor, porque aí ele já vai entrar com um nível maior de detalhe técnico. Então, vamos nessa.

---

← [Exemplo de um High Level Design Document](../m04-design-e-arquitetura/fc07-m04-a04-exemplo-de-um-high-level-design-document.md) · [Feature Design Doc](../m04-design-e-arquitetura/fc07-m04-a06-feature-design-doc.md) →
