---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Prompts elaborados"
aula: 1
titulo: "Entendendo Chain of Thought (CoT)"
duracao: "09:46"
status: transcrita
conteudo_id: 15952
video_id: "dd607dfb-bd9a-480c-9071-05fd1c056c1c"
temas: []
---

# Entendendo Chain of Thought (CoT)

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Prompts elaborados](f430-m04-prompts-elaborados.md)

← [One Shot e Few Shot](../m03-prompts-comumente-utilizados/f430-m03-a04-one-shot-e-few-shot.md) · [Limitacoes e estrutura do CoT](../m04-prompts-elaborados/f430-m04-a02-limitacoes-e-estrutura-do-cot.md) →

## Resumo da plataforma

### Chain of Thought
Chain of Thought é uma técnica de engenharia de prompt que instrui o modelo a explicitar etapas intermediárias do raciocínio, em vez de produzir apenas a resposta final. Ela se torna valiosa quando a tarefa exige lógica, decomposição de problema ou operações encadeadas, porque reduz saltos implícitos no processamento da resposta. Em desenvolvimento de software, isso aumenta a utilidade da IA em cenários nos quais a qualidade depende da sequência de análise, não só do resultado final. O ponto central é simples: pedir o passo a passo tende a tornar a resposta mais confiável, auditável e ajustável.

### Por que zero shot, one shot e few shot não bastam
Zero shot, one shot e few shot continuam úteis como formatos básicos de prompting, mas frequentemente deixam a IA restrita a respostas diretas demais para problemas compostos. Quando o desenvolvedor fica apenas nesses formatos, perde a oportunidade de orientar como o modelo deve raciocinar diante de bugs, planejamento técnico ou comparação de soluções. O limite aparece quando a tarefa depende de etapas intermediárias que precisam ser construídas e verificadas. Nesses casos, a diferença não está só no que pedir, mas em como induzir o modelo a pensar.

### Como o raciocínio passo a passo melhora a resposta
Quando o modelo externaliza o raciocínio, cada etapa intermediária passa a servir de contexto para a etapa seguinte dentro da mesma resposta. Isso cria um efeito cumulativo: a análise inicial organiza o problema, as etapas seguintes refinam a interpretação e a conclusão tende a sair mais consistente. O mecanismo se parece com cálculo mental em várias fases: primeiro se resolve uma parte, depois esse resultado parcial alimenta a próxima operação. Em tarefas técnicas, esse encadeamento ajuda a evitar respostas superficiais ou mal estruturadas.

### Origem da técnica e relação com reasoning embutido
A formalização mais conhecida dessa abordagem aparece no paper de 2022 “Chain-of-Thought Prompting Elicits Reasoning in Large Language Models”. A ideia ganhou força porque mostrou melhora de desempenho ao induzir o modelo a construir uma linha explícita de raciocínio. Recursos atuais como Advanced Reasoning, Reflection ou modos semelhantes embutem esse comportamento no próprio modelo, o que sinaliza que o raciocínio guiado deixou de ser apenas uma técnica externa e passou a influenciar a arquitetura de uso dos modelos. Ainda assim, o fato de o modelo já raciocinar internamente não elimina o valor de pedir esse encadeamento no prompt.

### Advanced Reasoning não substitui o prompt bem estruturado
Modelos com reasoning embutido já produzem etapas internas de análise antes de responder, como quando inferem se a pergunta trata de complexidade, número de comparações, trocas ou análise Big O em algoritmos de sorting. Isso melhora a resposta base, mas não garante que o foco do raciocínio esteja alinhado com a necessidade do desenvolvedor. Ao explicitar no prompt que a resposta deve seguir um encadeamento lógico, você restringe melhor o caminho analítico e aumenta a precisão do resultado. Em outras palavras, reasoning nativo ajuda, mas prompting orientado continua mudando a qualidade da saída.

### Quando usar em desenvolvimento de software
Chain of Thought é especialmente útil em diagnóstico de falhas e bugs, porque obriga a IA a decompor sintomas, hipóteses e verificações antes de concluir. Também funciona bem em planejamento técnico, quando é necessário ordenar etapas, dependências e critérios de decisão. Outro uso forte aparece na comparação entre abordagens, já que o modelo consegue justificar trade-offs de forma mais estruturada. Sempre que o problema exigir processo, não apenas resposta, essa técnica tende a ser mais adequada.

### Exemplo: as bolas de tênis de Roger
O exemplo clássico do paper mostra por que etapas intermediárias importam. Dado o problema “Roger tem cinco bolas de tênis e compra duas latas com três bolas cada”, a resposta correta depende de decompor a situação em partes: começar com 5, calcular 2 × 3 = 6 e então somar 5 + 6 = 11. Quando essa linha é explicitada, o modelo não apenas acerta com mais facilidade, mas deixa claro como chegou ao resultado. Esse padrão é o mesmo que interessa em tarefas técnicas: tornar visível a sequência que sustenta a conclusão.

### Comparações e auditabilidade
Comparar respostas com e sem cadeia de pensamento ajuda a materializar o ganho da técnica. Sem etapas intermediárias, a IA pode acertar ou errar sem deixar claro onde interpretou mal o problema; com o raciocínio exposto, fica mais fácil auditar a conclusão e corrigir desvios. Isso é particularmente relevante para desenvolvedores, porque debugging e análise arquitetural dependem de rastrear decisões. Uma resposta auditável vale mais do que uma resposta apenas convincente.

### Base para técnicas posteriores
Chain of Thought funciona como fundamento para técnicas posteriores de estruturação, comparação de alternativas, consistência e integração com ações externas. A ideia central permanece a mesma: melhorar a qualidade da resposta ao controlar melhor o processo de raciocínio. Retomando zero shot, one shot e few shot, eles continuam úteis como ponto de partida, mas o salto de capacidade aparece quando o prompt passa a orientar como o modelo deve pensar. Esse é o motivo de Chain of Thought ser uma referência conceitual para os próximos desdobramentos.

## Transcrição

**[00:00]** Bom, pessoal, a gente falou ali sobre one shot, zero shot, few shot, que são as formas mais simples de você trabalhar no dia a dia e é o ponto mais comum ali quando a gente está usando inteligência artificial, independência para desenvolvimento. O grande ponto é que quando a gente está trabalhando com desenvolvimento, muitas vezes a gente só fica aquele zero shot, one shot, few shot. E a gente limita a nossa inteligência artificial a realizar tarefas complexas para a gente, porque eu acredito que, grande, a esmagadora maioria das pessoas no mundo, essa é a minha tese, e a maioria dos desenvolvedores que pelo menos eu conheço, eles só arranham a ponta do iceberg, porque eles estão ali focados naquele zero shot, one shot, few shot.

**[00:58]** Eu não sei você, nos dias de hoje, como que você trabalha, mas saiba que há um mundo muito maior que aqueles três formatos que são os mais utilizados na minha opinião. E um dos formatos que são extremamente importantes e que ele começa a mudar o jogo aí na hora que a gente principalmente está desenvolvendo com o IA é o que a gente chama de Chain of Thought. O Chain of Thought, o encadeamento de pensamento, ele é uma técnica de engenharia de prompt que ele instrui o modelo a externalizar o seu raciocínio passo a passo. Então, guarde bem essa palavra, passo a passo. Ele vai permitir que ele resolva as nossas tarefas que exigem lógica, que possuem múltiplas etapas ou operações intermediárias.

**[01:54]** Ao invés de dar apenas a resposta final, o modelo mostra o seu processo de pensamento. O interessante é que quando o modelo mostra o processo de pensamento dele, a próxima resposta que ele dá, ele usa a própria resposta que ele deu anterior como um contexto pra que a próxima seja melhor. No mesmo prompt. No mesmo, na mesma resposta, certo? Ou seja, ele começa a externalizar o pensamento e conforme ele vai pensando, melhor ele vai ficando. É mais ou menos quando a gente quer fazer uma conta de cabeça e essa conta tem múltiplas etapas. Então, eu falo assim, 1 mais 1 é 2. Agora, se eu pegar esse 2 mais 7 dá 9. Sabe quando a gente começa a fazer e a gente mesmo monta o raciocínio na nossa cabeça?

**[02:46]** É o que a gente consegue fazer com a Yaku Chain of Thought, tá? Então, é uma técnica formalizada, chamada de Chain of Thought Prompting Elicitics Reasoning in Large Language Models, tá? Isso apareceu em 2022, né? E basicamente, os modelos começaram a ter melhores desempenhos quando essa técnica começou a ser desenvolvida pelo fato de induzir a IA a pensar. Basicamente isso. Eu acho que você já deve ter ouvido falar ou já deve ter testado algum modelo com algo que é chamado de Advanced Reasoning, ou seja, Reasoning é basicamente razão, ou seja, quando a gente fala em Advanced Reasoning, normalmente a gente já ouviu falar em modelos, por exemplo, como os modelos O3, se não me engano, da OpenAI, a gente tem o Gemini com Reasoning, eu acho que o Gemini foi um dos primeiros caras aí a trabalhar com isso.

**[03:48]** E o que que significa? Eu não sei se você já utilizou, acredito que sim, mas na hora que você escreve algo, tá, ele começa a pensar passo a passo ali na resposta pra você. Vou pegar um exemplo bem simples aqui pra gente trabalhar, vou pegar um modelo aqui do GPT, onde a gente tem aqui, ó, Reasoning, ele está trabalhando aqui como reflexão, né, o meu está trabalhando aqui o World Tree, por exemplo, né, e eu vou pensar assim, olha, responda como eu posso fazer cálculos específicos de algoritmos de sorting.

**[04:38]** Quando eu coloco isso aqui, ela está dando um pensando aqui para mim. E esse pensando significa que ela, internamente, ela está gerando um encadeamento de pensamento para ficar melhor o nível de resposta. Ou seja, os próprios modelos de inteligência artificial, eles começaram, no final das contas, a embutir o próprio chain of thought no próprio modelo. E qual que é o nosso maior problema? Eu vou trazer isso aqui pra vocês, mas aqui, ele trouxe um resultado aqui, define o que importa, ele trouxe, perceba que ele sempre tá trabalhando aqui passo a passo, mas o mais interessante é que quando você clica aqui você vê ele pensando de como que ele vai responder, o usuário me pediu pra explicar, daí ele fala, ok eu acho que ele está se referindo a calcular a complexidade o número de comparações, troca custo, como análise big ou pode ser que ele queira isso, Então você consegue perceber que ela está gerando uma linha de raciocínio para ela mesma.

**[05:47]** Qual que é o problema disso aqui? E de nós desenvolvedores? O problema é que quem já ouviu falar em chain of thought e quando ficou sabendo que existe essa forma de advanced reasoning essas pessoas pararam de utilizar o chain of thoughts de forma expressiva nos seus próprios prompts partindo do princípio que a IA ela já faz isso no próprio modelo e sim, ela já faz isso no próprio modelo. E sim, ela já faz isso no próprio modelo. Mas, se você utilizar essa técnica no seu próprio prompt, mesmo trabalhando com um modelo que faz isso, o seu nível de resposta também é diferente.

**[06:38]** Então, quando a gente está falando de Advanced Reasoning, ele basicamente foi criado em cima da ideia dessa técnica do Chain of Thoughts, tá? Então, quando que eu utilizo? Quando eu quero, por exemplo, tô dando exemplos aqui mais técnicos, quando eu quero fazer um diagnóstico de falhas de bug, quando eu quero fazer um planejamento mais lógico de processos, quando eu quero criar, por exemplo, argumentações comparativas entre diferentes abordagens então isso aí são pontos assim muito importantes, porque se tem uma coisa que a gente faz no desenvolvimento de software é tentar entender problemas é corrigir problemas é fazer com que esses problemas sejam resolvidos passo a passo, baseado em processos.

**[07:28]** E também, uma das coisas que a gente faz muito é ficar, inclusive, comparando abordagens. E quando você consegue gerar uma estrutura de pensamento, a IA consegue trazer isso de uma forma extremamente mais precisa. Também tem aqui paper do nosso querido Chain of Thoughts. E eu gosto bastante desses papers aqui, porque ele mostra, por exemplo, comparações. Um input foi o Roger tem cinco bolas de tênis, ele compra duas bolas de tênis, cada uma tem três, cada uma tem três, cada potinho tem três, quantas bolas ele tem? E daí a resposta foi 11. Agora, olha só que interessante, quando você fala isso, usando esse chain of thoughts, o que vai acontecer?

**[08:23]** Vai acontecer que ele vai começar a pensar de forma diferente, perceba que aqui eu falei pra ele né o paper falou olha, o Roger ele começou com 5 bolas, 2 camps de 3 bolas cada uma então eu tenho 6, então o total é onze, a resposta é onze. Então, quando eu coloco essa linha de pensamento, você faz com que a IA ela vai andando. Aí ele deu exemplo no caso da cafeteria, como é que fica? E aqui sem essa ideia da cadeia de pensamento. Então, se você perceber, ele está usando esses contextos para as próximas respostas, para as próximas interações.

**[09:11]** Então, vale a pena ler esse tipo de cara, porque ele mostra aqui para vocês as comparações. Essas comparações nos prompts são muito legais para você materializar mais aquilo que você tá aprendendo. Obviamente que a nossa ideia do nosso curso aqui, inclusive, é eu conseguir te ajudar a tangibilizar esses tipos de informação. Mas é importante você saber as fontes disso. Próximo vídeo a gente vai falar um pouco mais sobre Chain of Thoughts porque ele é a base para outros camaradas que vêm aí na frente.

---

← [One Shot e Few Shot](../m03-prompts-comumente-utilizados/f430-m03-a04-one-shot-e-few-shot.md) · [Limitacoes e estrutura do CoT](../m04-prompts-elaborados/f430-m04-a02-limitacoes-e-estrutura-do-cot.md) →
