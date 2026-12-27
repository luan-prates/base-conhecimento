---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Estrutura básica de prompts"
aula: 1
titulo: "Estruturação de Prompts"
duracao: "01:58"
status: transcrita
conteudo_id: 16610
video_id: "a99829c0-b2c6-4957-888a-506b872fda28"
temas: []
---

# Estruturação de Prompts

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Estrutura básica de prompts](fc06-m04-estrutura-basica-de-prompts.md)

← [Demonstração prática para batch prompting](../m03-conceitos-importantes/fc06-m03-a10-demonstracao-pratica-para-batch-prompting.md) · [Uma simples correção de Bug](../m04-estrutura-basica-de-prompts/fc06-m04-a02-uma-simples-correcao-de-bug.md) →

## Resumo da plataforma

### Prompt como artefato projetado
Prompt não é improviso textual; é um artefato projetado para induzir um comportamento específico do modelo. Isso importa porque a qualidade da resposta depende menos de “escrever bonito” e mais de explicitar intenção, contexto e formato esperado. Quando o prompt é tratado como projeto, ele passa a ser ajustado conforme o caso de uso, em vez de reaproveitado como uma fórmula universal.

### Não existe estratégia coringa
Nenhuma estratégia de prompting resolve todos os problemas com o melhor resultado em qualquer cenário. Um workflow de desenvolvimento, um agente que atende cliente, uma exploração para decidir arquitetura e a geração de um documento exigem estruturas diferentes porque pedem raciocínios, restrições e saídas distintas. A consequência prática é simples: escolher a estrutura do prompt faz parte da solução, não é um detalhe de implementação.

### O caso de uso determina a estrutura
A estrutura adequada nasce do objetivo operacional do prompt. Se a tarefa é apoiar um workflow de desenvolvimento, a organização tende a privilegiar etapas, critérios e continuidade entre interações; se a tarefa é responder ao cliente final, o foco muda para robustez, interpretação de entradas variadas e consistência de resposta. Quando o objetivo é explorar alternativas de arquitetura, o prompt precisa abrir espaço para comparação e análise; quando a meta é gerar um documento, a prioridade passa a ser formato, seções e completude.

### Organização em partes e seções
Separar o prompt em partes e seções reduz a mistura de intenções dentro do mesmo pedido. Em vez de concentrar tudo em um bloco único, a estrutura pode distinguir objetivo, contexto, tarefa e saída esperada, o que torna a instrução mais legível tanto para quem escreve quanto para o modelo. Essa organização não é um template fixo, mas uma forma de tornar explícito o que antes estava implícito e ambíguo.

### Redução de ambiguidade e previsibilidade
Ambiguidade surge quando o prompt mistura exploração, análise e geração sem dizer qual delas tem prioridade. Ao reorganizar o mesmo pedido em seções, fica mais claro o que o modelo deve fazer, com base em qual contexto e em que formato deve responder. O efeito esperado é maior previsibilidade: a resposta tende a variar menos de forma indesejada e a ficar mais alinhada ao resultado que o caso de uso realmente pede.

### Reconhecimento de padrões em prompts
Observar prompts prontos ajuda a identificar padrões recorrentes de estruturação. Esse reconhecimento não serve para copiar cegamente um formato, mas para perceber como diferentes tipos de problema pedem diferentes arranjos de instruções. Com o tempo, esse repertório permite diagnosticar prompts confusos e reorganizá-los de forma mais intencional.

## Transcrição

**[00:01]** Bom, pessoal, agora chegou a hora de a gente falar sobre estruturação de prompts e estratégias de utilização. A primeira coisa que eu já quero começar deixando claro aqui pra você, tá? Independente da estratégia que você vá utilizar pra estruturar os seus prompts, Essas estratégias não conseguem ser coringas, ou seja, uma estratégia vai fazer com que você consiga resolver todos os seus problemas da sua vida com prompts e você sempre vai ter o melhor resultado. Entenda que quando você quer trabalhar com um processo de workflow de desenvolvimento, provavelmente você vai usar um tipo de estrutura. Se você precisa desenvolver um agente que precisa, vamos dizer assim, processar qualquer tipo de informação para responder ao cliente final, você vai ter uma outra estrutura.

**[00:46]** Se você quiser fazer uma exploração e entender melhores estratégias para chegar na arquitetura do software que você quer, novamente, é um outro tipo de prompt. Eu preciso gerar um documento, outro tipo de prompt também. Então, o ponto principal desse capítulo aqui é que você entenda que essas estratégias para a gente estruturar prompts vão dar algumas bases para a gente. Porém, o que eu vou trazer aqui para vocês é uma base inicial para que você entenda como que você pode estruturar os seus prompts, não necessariamente da forma como eu vou mostrar, mas ele pelo menos consegue abrir um pouco mais a sua mente de partes e sessões no processo de estruturação. Então, esse aí é o nosso principal objetivo e eu vou trazer aqui alguns exemplos e a gente também vai praticar bastante em relação a isso e nós vamos ver alguns prompts prontos para que você consiga identificar esses tipos de padrão. Maravilha? Então, vamos nessa, pessoal, porque a gente vai falar sobre estruturação de prompts agora.

---

← [Demonstração prática para batch prompting](../m03-conceitos-importantes/fc06-m03-a10-demonstracao-pratica-para-batch-prompting.md) · [Uma simples correção de Bug](../m04-estrutura-basica-de-prompts/fc06-m04-a02-uma-simples-correcao-de-bug.md) →
