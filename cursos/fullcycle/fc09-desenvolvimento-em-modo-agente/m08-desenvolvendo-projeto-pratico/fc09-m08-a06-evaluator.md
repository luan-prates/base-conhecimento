---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 6
titulo: "Evaluator"
duracao: "03:31"
status: transcrita
conteudo_id: 17981
video_id: "a85677cf-46ef-4ab4-a3bb-8f291982c309"
temas: []
---

# Evaluator

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [Desenvolvendo Landing Page](../m08-desenvolvendo-projeto-pratico/fc09-m08-a05-desenvolvendo-landing-page.md) · [Avaliação e report gerado](../m08-desenvolvendo-projeto-pratico/fc09-m08-a07-avaliacao-e-report-gerado.md) →

## Resumo da plataforma

### Avaliação externa com um agente separado
Um evaluator é uma skill usada para verificar uma feature depois que a implementação já foi concluída. Mesmo quando o agente implementador faz autoverificação, uma avaliação separada adiciona uma visão externa e pode encontrar problemas que passaram despercebidos no fluxo principal. Retomando o uso do `contract.md`, o evaluator não redefine os critérios de aceitação: ele os consome como referência objetiva para julgar se a entrega realmente corresponde ao que foi especificado.

### Papel do `contract.md` na avaliação
O `contract.md`, definido anteriormente como contrato de implementação e aceitação, vira aqui a base operacional da checagem. Em vez de avaliar “por impressão”, o evaluator compara a feature com critérios já estabelecidos para aquela página ou comportamento. Isso reduz subjetividade e aproxima a validação do que foi pedido originalmente.

### Uso combinado de `progress.json`, contrato e identificação da feature
A skill de evaluator consulta o `progress.json` para localizar o contexto da execução e identificar o que precisa ser avaliado. Junto com isso, ela acessa o contrato correspondente e recebe explicitamente qual feature deve inspecionar. Essa combinação evita avaliações soltas e amarra a verificação ao escopo correto do projeto.

### Saídas produzidas pelo evaluator
A avaliação pode gerar diferentes evidências: screenshots, um report final e mensagens no chat com as descobertas encontradas. Cada formato serve a um nível distinto de inspeção: screenshots ajudam na validação visual, o report consolida o resultado e o chat expõe observações rápidas ou problemas detectados. O valor do evaluator não está só em dizer “passou” ou “falhou”, mas em registrar por que chegou àquele resultado.

### Execução guiada por steps
Essa skill segue uma sequência explícita de ações: olhar o projeto, carregar o projeto, acessar o contrato e executar verificações para confirmar se está tudo ok. Quando a avaliação precisa ser confiável, detalhar os steps reduz ambiguidade e limita interpretações excessivamente livres do modelo. Esse desenho é especialmente útil em tarefas em que o custo de um falso positivo é alto.

### Granularidade da skill e nível de restrição
Skills pequenas funcionam bem quando a tarefa é simples e o modelo consegue inferir o restante com segurança. Já em avaliações mais sensíveis, uma skill mais completa e restritiva permite controlar melhor o comportamento esperado e acompanhar cada etapa da execução. A escolha entre concisão e detalhamento não é fixa: ela depende do contexto, do risco da tarefa e do grau de autonomia que se quer dar ao agente.

### Custo adicional de adicionar um evaluator
Adicionar um evaluator aumenta o custo operacional porque introduz mais uma execução de agente e, portanto, mais consumo de tokens. Esse custo precisa ser justificado pelo ganho de confiança na entrega, principalmente quando a feature tem critérios de aceitação importantes ou impacto alto. Em fluxos mais rigorosos, usar evaluator é uma decisão deliberada de qualidade, não um passo obrigatório em qualquer cenário.

### Inferência do modelo e simplificação futura
À medida que os modelos ficam mais capazes, parte dos steps explícitos pode ser reduzida porque o agente passa a inferir melhor o procedimento adequado. Isso não elimina a necessidade de controle, mas muda o ponto de equilíbrio entre instrução detalhada e autonomia. Em contextos críticos, ainda faz sentido manter instruções mais prescritivas mesmo com modelos mais inteligentes.

## Transcrição

**[00:01]** Bom, pessoal, agora que ele terminou essa parte do desenvolvimento, a gente entra em outro aspecto aqui, que é a parte dos evaluators, tá? E é aqui que a gente tem que começar a tomar muito cuidado. Por que eu estou dizendo isso? Nós temos aqui uma feature, e essa feature foi desenvolvida, tá? Porém, nós temos aqui o nosso querido amigo aqui, chamado de contract.md. E esse contrato é o que definiu, basicamente, os critérios de aceitação pra que essa página ficasse do jeito que a gente queria, tá? E agora, o que eu tenho que fazer é, como que eu consigo colocar um outro agente, tá? Pra quê? Pra que ele consiga verificar o trabalho desse camarada.

**[00:46]** Esse cara, ele se autoverificou, tá? Em tese, ele fez o trabalho certo. Por outro lado, a gente sabe que ter um agente separado para isso vai conseguir ter uma visão de fora e eventualmente pegar problemas que acabam acontecendo, tá? Não sei se ele vai pegar problema agora, não sei se vai deixar de pegar e tudo mais, mas é importante que a gente saiba que nós temos um outro avaliador. Um outro ponto importante também no meio dessa história. Uma vez que você tem um outro avaliador, você vai ter mais custo no meio desse processo, porque vai ser mais a gente rodando, gastando mais tokens. Então sempre vai, você determina se você vai querer colocar um evaluator em cima disso ou não, tá? Aqui eu estou fazendo by the book para que a gente veja todo esse processo, beleza? Então vamos nessa, aqui se a gente olhar, nós temos um...

**[01:43]** Cadê o nosso camarada? Um camarada chamado de evaluator. Cadê o nosso camarada? Evaluator. Isso aqui é uma skill, tá? E essa skill, basicamente, o que ela vai fazer? Ela vai olhar o nosso progress.json, inclusive, ela vai ver o nosso contract, a gente vai falar qual é a feature que a gente quer que ela avalie, e daí ela vai avaliar e também dar a resposta do que ela achou em relação àquilo, né? Então, ela vai trazer... aqui para mim. Então ela pode trazer em formatos de screenshots, ela pode gerar um report final e ela pode colocar no chat quais foram as descobertas ali para ela. Então tem todos os passos das resoluções que ela pode utilizar. Novamente, eu não vou ficar aqui, vamos dizer assim... explicando, lendo cada detalhe, porque eu acho que você pode olhar, ler com calma e etc, mas basicamente ela vai olhar o projeto, vai carregar o projeto e vai acessar aquele contrato, vai fazer as verificações para ver se está tudo ok. Então assim, são bastante steps.

**[02:47]** Eu sou uma pessoa que eu gosto de criar skills bem pequenas, mas dependendo do que eu for avaliar, eu gosto de ser bem restritivo, tá? E isso aí é meio que controverso, tem gente que gosta, tem gente que não gosta. Então, dependendo do contexto, eu quero uma skill que tenha meia dúzia de linhas. E dependendo do contexto, eu prefiro que uma skill seja mais completa, que eu consiga seguir passo a passo do que ela tem que fazer. Então, isso vai depender e, obviamente, quanto mais inteligente o nosso modelo fica, esses passos a gente vai diminuindo porque ele já consegue fazer por inferência. Então, o nosso passo agora aqui vai ser deixar para a gente rodar o nosso evaluator. Eu vou fazer isso no nosso próximo vídeo.

---

← [Desenvolvendo Landing Page](../m08-desenvolvendo-projeto-pratico/fc09-m08-a05-desenvolvendo-landing-page.md) · [Avaliação e report gerado](../m08-desenvolvendo-projeto-pratico/fc09-m08-a07-avaliacao-e-report-gerado.md) →
