---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 16
titulo: "Confrontando rules e skills"
duracao: "07:33"
status: transcrita
conteudo_id: 17659
video_id: "17aedd66-e216-4718-9c54-b5e429785d71"
temas: []
---

# Confrontando rules e skills

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Curadoria da skill de boas práticas do TypeORM](../m07-projeto-pratico-workflow-base/fc08-m07-a15-curadoria-da-skill-de-boas-praticas-do-typeorm.md) · [Introdução ao MCP](../m07-projeto-pratico-workflow-base/fc08-m07-a17-introducao-ao-mcp.md) →

## Resumo da plataforma

### Contradição entre rules e skills
Rules definem restrições e padrões obrigatórios do projeto; skills trazem boas práticas e orientação sob demanda. Quando os dois artefatos divergem, a IA passa a receber instruções concorrentes e pode gerar código inconsistente, mesmo que cada fonte, isoladamente, pareça correta. O problema não é repetir uma orientação em ambos, porque redundância pode reforçar comportamento desejado; o problema real é permitir que uma skill abra exceções que a rule proíbe.

### Validação sistemática do alinhamento
A comparação entre rules e skills precisa ser tratada como uma etapa explícita da fundação de IA, não como revisão informal. O objetivo é classificar cada relação como contradição ou complementaridade, porque os dois casos exigem respostas diferentes: complementaridade pode ser mantida, enquanto contradição exige decisão arquitetural. Retomando a curadoria de skills já estabelecida, aqui a curadoria deixa de ser apenas estrutural e passa a ser semântica.

### Contradições afetam o comportamento do modelo
Uma contradição não é só um problema documental; ela altera o espaço de decisão do modelo. Se a rule fixa `UUID` como `primary key`, mas a skill apresenta `auto-increment`, `UUID`, chave customizada e chave composta como opções igualmente válidas, o modelo pode escolher uma estratégia incompatível com o projeto. Nesse caso, a skill precisa ser reescrita para refletir a obrigatoriedade definida na rule, em vez de preservar alternativas genéricas.

### Filosofias conflitantes em decisões de ORM
Retomando as rules de TypeORM já definidas, o ponto novo aqui é que uma skill pode embutir uma filosofia operacional diferente da adotada no projeto. No caso de carregamento de relacionamentos, uma orientação pode favorecer `eager loading` em cenários menores, enquanto outra trata carregamento explícito como padrão e deixa `eager` apenas para baixa cardinalidade. As duas abordagens podem ser tecnicamente defensáveis, mas não devem coexistir como defaults no mesmo contexto, porque isso torna a geração de código imprevisível.

### Tratamento de erro depende do tipo de execução
A regra de sempre relançar a exceção após um `catch` funciona bem no fluxo web quando o objetivo é não esconder falhas da camada superior. Essa orientação deixa de ser universal quando o processo roda em background, como `event handlers`, `cron jobs` ou pipelines assíncronos, porque relançar pode derrubar o worker ou interromper processamento contínuo. A solução não é abandonar a rule, mas refiná-la com escopo: uma política para requisições HTTP e outra para processos assíncronos.

### Controller fino não deve absorver orquestração de negócio
Lembra do controller REST fino já definido anteriormente: ele continua recebendo a requisição, delegando para a camada de serviço e retornando a resposta. O conflito aparece quando a skill sugere que o controller coordene criação de ordem, pagamento e notificação, o que introduz regra de negócio e orquestração na borda HTTP. Quando isso acontece, a skill está desalinhada com a arquitetura do projeto e precisa ser corrigida, não apenas tolerada.

### Complementaridade é desejável, contradição é inaceitável
Nem toda diferença entre rule e skill é um problema. Quando uma detalha ou reforça a outra sem mudar a decisão arquitetural, há complementaridade, e isso melhora a precisão da IA. O trabalho de revisão consiste justamente em separar reforço útil de conflito real, para que o modelo receba um conjunto coerente de instruções.

### Processo de correção e revalidação
O alinhamento não termina na primeira varredura. O fluxo correto é gerar um plano com os conflitos encontrados, transformar esse diagnóstico em registro auditável, aplicar correções nas rules ou nas skills e executar nova validação até zerar as contradições. Esse ciclo é reproduzível em qualquer stack, porque o princípio não depende de NestJS ou TypeORM, mas da consistência entre instruções obrigatórias e guias auxiliares.

## Transcrição

**[00:00]** Nesta aula nós vamos confrontar as rules com as skills. É muito comum nesse modelo que nós estamos trabalhando de ter nas rules os padrões do projeto, todas as regras definidas, como nós queremos que sejam as coisas, disso estar contradizendo com as skills. Nós temos duas skills de boas práticas do NestJS e do TypeORM, mas nós não verificamos se alguma regra aqui, se alguma boa prática está indo na direção contrária das regras. Então, nós precisamos fazer essa validação. Pode ser que em boas práticas nós estamos dizendo as mesmas coisas algumas mesmas coisas isso não tem problema porque acaba gerando reforço mas nós não possamos ser contraditórios e com certeza nós temos várias coisas aqui nas boas práticas que não estão nas regras então eu quero é confronte as rules com as skills disponíveis para ver se há contradição ou se são complementares.

**[01:26]** Vamos colocar o modo plain e pronto. Então ele vai varrer e vai fazer uma tabela com os problemas encontrados. E aí nós precisamos fazer essas correções, porque imagine que nas boas práticas do Nest diz que o módulo deve ser feito, ou na verdade um controller deve ser feito de uma forma. E aí nós dissemos aqui que O controller tem que seguir rest, isso provavelmente deve estar lá, mas às vezes o tratamento de erros está reforçando algo diferente. Então, nós precisamos bater. Vamos aguardar para ver o resultado. Pronto, ele terminou o plano e nós temos situações muito interessantes. Foram encontradas. Ele identificou as nove rules com as 56 skills que, na verdade, estão nas subpastas das skills. Ele encontrou contradições que requerem a ação que ele recomenda. São 4, 5, 6, 7. E situações complementares. Então, nesse caso, tanto a skill ou a rule está complementando uma a outra.

**[02:42]** que é muito bom. Então, temos apenas essas sete contradições. Vamos entender um pouco dessas contradições, porque isso é crucial para o sucesso do uso da IA. Já está falando da estratégia de primary key. Na rule, nós definimos que o UID é primary key, absoluto. Agora, já na skill, está falando que nós podemos escolher várias estratégias, como auto-incremento, UID, custom, compositive. Então, ele está falando que, como a rule definiu algo como obrigatório, nós precisamos alinhar para que a skill também fale isso, porque pode ser que o modelo entenda que ele pode implementar um auto-incrementado. Isso precisa ser melhor definido. A estratégia de aggregated loading, que corresponde à questão dos relacionamentos, como que os relacionamentos vão ser carregados pelo type RM, Definimos que o agger loading é preferível para situações menores, onde eu tenho poucos relacionamentos. Já a skill prefere um carregamento Como a Rule favorece o Eager como Default, a Skill favorece um Loading explícito como Default e relega Eager apenas para baixa cardinalidade onde nós não temos mil relacionamentos então são filosofias diferentes então ele está a skill está dizendo olha posso trabalhar com laser que não vai ter problema posso fazer algumas carries mas a princípio isso não é um problema para o projeto mas é em outras situações então precisa alinhar isso aqui também em questão de tratamento de erro o cat precisa sempre

**[04:36]** lançar um erro. Se eu faço um try-catch para poder fazer alguma coisa, depois eu preciso continuar subindo o erro. Foi exatamente isso que foi definido aqui em serviço, mas na skill mostra uma situação relevante que quando nós temos processos em background ou event handlers, ou cronjobs, se eu lançar o erro pra cima, vai crachar o processo, pode crachar o processo. Então aqui a esquilha está correta. Para situações web, isso aqui, que foi o nosso foco, está ok, mas no nosso projeto nós vamos ter um processo de background para processar os vídeos. Então isso aqui também deveria estar alinhado. Questão de orquestração no controller versus um controller fino. Nós definimos que o controller apenas recebe requisição HTTP e delega para a camada de serviço e retorna resposta. Já na skill, ele está colocando um pouco de regra de negócio no controller, como vou criar ordem, passar ordem para pagamento, notificação. Isso aqui nós não queremos. Isso aqui, de fato, está errado na skill. Preciso definir também. Enfim, nós temos outras questões aqui.

**[05:45]** que precisam ser definidas. Isso é a fundação de A. Isso aqui é essencial. Você vai com certeza instalar as suas Skills e isso precisa de coradoria também, senão Você vai começar a ter situações, poxa, mas isso aqui não está acontecendo da forma que eu esperei. Você intera novamente, aí tem outros resultados, as outras pessoas do seu time também começam a ter uma experiência ruim. Então, isso aqui precisa estar muito bem alinhado. Não adianta nada eu ter skills que vão me ajudar em várias situações se elas estão desalinhadas com as rules. Eu não quero resolver essas questões mostrando toda a interação porque nós vamos ficar aqui esperando e cortando muito vídeo para cada situação, qual é a escolha que eu vou fazer. Então, eu vou fazer a resolução disso mantendo todo o histórico do prompt que vocês vão poder auditar depois, ver como eu resolvi. Mas eu já vou falar o processo que eu vou usar.

**[06:49]** Eu vou gerar um Markdown disso, desse plano. Vou fazer mais algumas interações até que eu esteja satisfeito com todo o alinhamento. Vou pedir para que ele faça as correções e ele vai ficar totalmente no histórico de versão. Eu vou trazer isso na aula seguinte. Mas o meu objetivo não é ficar fazendo correções pontuais, discutindo questões tecnológicas do Node ou do NestJS. É mostrar essa ideia para que você possa fazer em qualquer stack que você quiser. Então a ideia é justamente essa, interagir com esse plano, produzir um plano final, fazer a ação e depois revalidar até não ter nenhuma contradição mais.

---

← [Curadoria da skill de boas práticas do TypeORM](../m07-projeto-pratico-workflow-base/fc08-m07-a15-curadoria-da-skill-de-boas-praticas-do-typeorm.md) · [Introdução ao MCP](../m07-projeto-pratico-workflow-base/fc08-m07-a17-introducao-ao-mcp.md) →
