---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 6
titulo: "Executando simplify"
duracao: "05:31"
status: transcrita
conteudo_id: 17994
video_id: "4636497c-d1cd-439f-8d48-5622e126ac80"
temas: []
---

# Executando simplify

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Validando imlpementação](../m10-nova-feature-desafio-inicial/fc09-m10-a05-validando-imlpementacao.md) · [AGENTS.md improver](../m10-nova-feature-desafio-inicial/fc09-m10-a07-agents-md-improver.md) →

## Resumo da plataforma

### Papel do `simplify` no fluxo de entrega
Rodar `simplify` perto do fim da implementação adiciona uma etapa de refino estrutural antes do fechamento da branch. A função dessa etapa é procurar oportunidades de simplificação, extração, agrupamento e redução de duplicação sem alterar o objetivo funcional da feature. Retomando o fluxo de upload já validado anteriormente, o foco aqui deixa de ser comportamento de negócio e passa a ser qualidade interna do código. Esse uso transforma o `simplify` em um passo recorrente de acabamento técnico antes de novos commits finais ou da consolidação da pull request.

### Revisão automatizada por múltiplos agentes
A simplificação pode ser precedida por uma revisão distribuída em agentes especializados, cada um observando aspectos como eficiência, reuso e simplificação. Em vez de analisar o código de forma genérica, esses agentes operam sobre o diff da implementação e procuram melhorias localizadas no que acabou de ser alterado. Isso reduz o escopo da revisão e aumenta a chance de encontrar ajustes concretos, como código duplicado ou métodos sem utilidade. Um exemplo citado é a detecção de um `dead update method` no `video repository`, que sinaliza código potencialmente removível ou refatorável.

### `Simplify` como etapa acoplável ao agente de desenvolvimento
O `simplify` pode ser incorporado ao próprio agente que implementa a feature, como uma instrução de fechamento da tarefa. Essa decisão automatiza o hábito de revisar a estrutura do código ao final do trabalho, mas não precisa ficar presa a um plugin específico. O ponto central é o comportamento esperado do agente: depois de implementar, ele também tenta melhorar a forma do código. Isso torna o processo mais previsível e reduz a dependência de revisão manual para ajustes mecânicos.

### Gates como limite arquitetural
Os gates impedem que a simplificação ultrapasse os limites arquiteturais aceitos pelo projeto. Como um simplificador pode propor mudanças que alteram a organização do código além do desejado, testes e validações automáticas funcionam como barreiras objetivas contra desvios. Quando o gate falha, a refatoração proposta deixa de ser apenas “mais elegante” e passa a ser inválida para aquele contexto. Essa combinação permite aceitar agressividade na busca por simplificação sem perder controle sobre o padrão da base.

### Determinismo e amadurecimento das convenções
À medida que o software amadurece, as convenções internas ficam mais explícitas e o agente tende a se desviar menos. Ainda assim, pequenos desvios podem surgir, e o valor do gate está em ser determinístico: ele não negocia com interpretações subjetivas sobre estilo ou intenção. Se a mudança fere uma restrição codificada, ela é barrada. Isso estabiliza o uso de agentes de refatoração porque a decisão final deixa de depender apenas do julgamento do modelo.

### Isolamento de contexto para simplificação
Criar uma nova sessão para executar a simplificação melhora a qualidade do contexto fornecido ao agente. Mesmo quando subagentes usam janelas separadas, herdar uma sessão anterior pode carregar ruído, instruções antigas ou decisões que já não são relevantes para a etapa de refino. Limpar a sessão antes de pedir simplificação ajuda a concentrar o agente no diff atual e nas regras vigentes. Esse isolamento é especialmente útil quando a implementação passou por várias interações longas.

### Refatorar também inclui decidir não mudar
Uma boa etapa de simplificação não apenas altera código; ela também justifica o que não vale a pena alterar. O resultado útil não é “mudar o máximo possível”, mas deduplicar, reutilizar e simplificar apenas onde o ganho compensa. Quando o agente encontra um ponto e decide não mexer, a justificativa dessa decisão vira parte da revisão técnica. Isso evita refatorações cosméticas e preserva mudanças proporcionais ao benefício real.

### Aprendizado operacional e atualização de `Cloud.md` e `Agents.md`
Depois da execução, vale capturar o que o agente aprendeu, onde teve dificuldade e quais instruções poderiam evitar problemas futuros. Esse aprendizado pode ser consolidado em arquivos operacionais como `Cloud.md` e `Agents.md`, já introduzidos anteriormente como suporte ao trabalho dos agentes. A utilidade desses documentos aqui não é redefinir seu papel, mas registrar ajustes finos no processo: prompts melhores, restrições mais claras e verificações adicionais. Com isso, cada rodada de simplificação alimenta a próxima com contexto mais preciso.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, a gente basicamente fez todo esse processo, gerou uma pull request, fez o merge, a gente navegou, viu que ele fez o upload do arquivo e tudo mais. Alguns passos que eu sempre recomendo você fazer, eu não vou fazer isso até o fim, mas basicamente rodar um simplify antes de você fazer as pull requests ou gerar algum commit final. Muitas vezes, o que esse cara aí vai fazer? Ele vai te ajudar a tentar... a simplificar arquivos, agrupar, extrair, esse tipo de coisa. Isso faz parte do processo de desenvolvimento. Inclusive, você pode colocar isso, inclusive, no seu próprio agente. Então, no meu agente que fazia o desenvolvimento, eu podia pedir para ele dar um simplify no final ou alguma coisa desse tipo.

**[00:51]** Não teria problema nenhum, mas eu não quis deixar isso atribuído a um plugin específico, tá? Mas se você olhar agora aqui... Ele está fazendo um review aqui em três aspectos de eficiência. Aqui, a revisão de altitude e reuso de código. Aqui, provavelmente, ele vai ter mais um agente. São quatro agentes que ele deve estar rodando aqui. Eficiência, reuso e simplificação. Ele vai pegar tudo que ele encontrou em relação, dando um diff ali da implementação, e ele vai ver o que ele consegue melhorar para que esse código seja mais simplificado. Isso aí é um ponto importante que vale sempre a pena você fazer, tá? Isso já virou meio que padrão pra mim. Eu sempre rodo o simplify antes de fazer outros commits ou... Na realidade, você deixa ele fazer os commits e depois você pode rodar um simplify.

**[01:45]** E por isso que é importante você ter os testes, todos os gates organizados, porque às vezes o simplificador pode querer mudar um pouco a sua arquitetura. E aqui, do jeito que eu estou trabalhando, toda vez que ele tenta bater em qualquer coisa que vai sair do padrão do que eu estou imaginando de código, o que vai acontecer no final das contas é que o gate vai barrar. e aí ele é obrigado a seguir e se adaptar em relação à parte de como que acaba ficando, tá? O interessante é que, conforme o software vai amadurecendo, os padrões dentro de convenções já vão ficando mais claros, né? Então, raramente o agente vai querer se desviar, mas caso ele comece fazendo aqueles desvios pequenos e que sejam gritantes em algum momento para ferir o gate, o gate ele é, como que a gente pode dizer, determinístico, então a gente vai evitar esse tipo de problema.

**[02:36]** Então, esse aqui é o nosso primeiro aspecto que a gente tem que lembrar. Ele, eu acho que terminou de todos os agentes rodarem para fazer a verificação e agora provavelmente ele vai fazer o processo de simplificação. Outra coisa, se eu poderia, e eu recomendo, é que você crie uma nova sessão para fazer a simplificação. Perceba que eu não criei uma nova aqui, fiquei falando. Apesar de que, do subagente, ele usar uma nova janela de contexto, ele usou a janela anterior que eu tinha, eu poderia ter limpado a sessão. Acho que seria mais interessante aqui, tá? Então agora provavelmente ele encontrou aqui, ó. Inclusive encontrou um dead update method no video repository. Onde ele consegue fazer simplificação, Reuso e tudo mais. Galera, vou esperar ele terminar de trabalhar.

**[03:27]** E depois eu quero fazer algumas experiências aqui com Ele em relação ao que ele aprendeu, Aonde ele pode ter tido mais dificuldade ou coisas desse tipo que a gente Pode utilizar talvez ali no Cloud.md para acabar melhorando toda a experiência. Então vamos aguardar esse cara aí. Pronto, e aqui ele acabou rodando o simplificador e etc. E ele trouxe aqui o que ele acabou arrumando. Então, Ele reutilizou, deduplicou e fez essas duplicações aqui, E outros pontos que ele tinha achado, Ele achou que provavelmente não valeria a pena fazer isso, E ele trouxe o porquê que ele acabou não fazendo. Então, a gente fez mais esse processo, E eu poderia ter feito esse processo antes, mas novamente, Quando acontece isso aqui, commands commit push pr, Para que você possa subir esse tipo de pull request e etc.

**[04:33]** Agora, o lance é o seguinte, No próximo vídeo a gente vai voltar e nós vamos falar sobre o Cloud.md, o Agents.md, Para a gente reavaliar esse cara e ver como é que ele pode ter, No final das contas, Ficado desatualizado ou se tem coisa que a gente poderia melhorar e etc. Tem um plugin legal do Cloud para fazer esse tipo de verificação, Mas também você pode criar um prompt ou mesmo escrever, Perguntar para o Cloud o que você aprendeu nessa nova Sessão que pode evitar que eu tenha esse problema. A gente vai falar sobre isso ali no futuro. Só vou fazer o merge desse Ajuste aqui para mim e Vou já deletar o branch lá em cima.

**[05:28]** E a gente se vê aí no próximo vídeo.

---

← [Validando imlpementação](../m10-nova-feature-desafio-inicial/fc09-m10-a05-validando-imlpementacao.md) · [AGENTS.md improver](../m10-nova-feature-desafio-inicial/fc09-m10-a07-agents-md-improver.md) →
