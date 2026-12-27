---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 2
titulo: "3 níveis do SDD"
duracao: "08:20"
status: transcrita
conteudo_id: 17766
video_id: "6f23ece8-d1dd-4c93-b1e7-67415b952e85"
temas: []
---

# 3 níveis do SDD

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Introdução a SDD](../m02-sdd-fundamentos/fc09-m02-a01-introducao-a-sdd.md) · [Pontos importantes sobre SDD](../m02-sdd-fundamentos/fc09-m02-a03-pontos-importantes-sobre-sdd.md) →

## Resumo da plataforma

### Especificação como fonte da verdade
Spec-Driven Development usa a especificação como referência principal para gerar e validar software. Em vez de tratar a documentação como artefato secundário, o comportamento esperado vira um contrato explícito entre produto e desenvolvimento. Retomando a base já estabelecida de SDD, o ponto novo aqui é a centralidade operacional da especificação: ela não apenas orienta o trabalho, mas também serve de critério para verificar se o código gerado corresponde ao que foi pedido. Em ambientes com IA, isso exige mais contexto, mais restrições e menos ambiguidade.

### Spec First
Spec First é o nível em que a especificação vem antes do código, mas não continua viva durante a evolução do projeto. Ela serve bem para protótipos, tarefas isoladas ou a implementação de uma feature específica, especialmente quando se quer pedir à IA que gere algo pontual com base em um escopo claro. O ganho está em começar com intenção explícita e reduzir improviso na geração inicial. A limitação é que, depois da entrega daquela parte, a especificação deixa de participar do ciclo contínuo do sistema.

### Especificação ancorada ao código
No nível ancorado, a especificação permanece junto do código e é validada por testes ao longo do tempo. Retomando o bundle de documentação já mencionado na introdução ao SDD, ele deixa de ser apenas insumo de partida e passa a acompanhar a evolução do sistema feature por feature. Isso cria uma linha do tempo mais legível das decisões e dependências, o que ajuda a IA a entender contexto acumulado em vez de operar apenas sobre pedidos isolados. Esse é o ponto em que especificação, implementação e validação começam a formar um ciclo contínuo.

### Desafios de manter especificações vivas
Manter especificações persistidas é difícil porque projetos mudam de direção, decisões são revistas e documentos podem se contradizer com o tempo. Exigir documentação totalmente livre de ambiguidades tende a ser irrealista, mas ainda assim vale preservar histórico, sequência de features e relações de dependência. Mesmo sem perfeição, essa continuidade aumenta a clareza disponível para a IA. Quanto melhor ela enxerga a trajetória do sistema, melhor consegue inferir intenção e produzir mudanças coerentes.

### Granularidade e inferência dos modelos
A evolução dos modelos reduz a necessidade de detalhamento extremo em toda documentação. Em muitos casos, a IA já consegue preencher lacunas por inferência, desde que exista contexto suficiente e uma trilha consistente do projeto. Isso não elimina a especificação; apenas muda o ponto ótimo entre detalhar tudo e confiar parcialmente na capacidade do modelo. O objetivo continua sendo manter a especificação atrelada ao ciclo do sistema, não escrever documentos excessivos sem retorno prático.

### Spec as Source
Spec as Source é o nível em que a especificação se torna o único lugar de edição, e o código é sempre regenerado a partir dela. Nesse modelo, alterações manuais no código deixam de ser parte normal do fluxo: para mudar o sistema, muda-se a especificação. A vantagem é máxima consistência entre intenção declarada e implementação produzida. A exigência, porém, é alta, porque o processo precisa tolerar regeneração frequente e minimizar a necessidade de ajustes fora da especificação.

### Limites práticos do modelo total
A forma mais rígida de Spec as Source ainda parece distante ou, pelo menos, menos literal do que a formulação ideal sugere. Já é comum reduzir drasticamente a escrita manual de código e deixar para humanos apenas ajustes periféricos, como configurações ou correções pontuais fora da lógica principal. Isso indica uma transição real: programar deixa de significar escrever cada `if` manualmente e passa a significar controlar intenção, contexto e restrições. O avanço do SDD, portanto, não é binário; ele acontece como aumento progressivo do papel da especificação na produção do software.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente tem algumas expectativas aqui mais alinhadas de como que vai funcionar aqui o nosso processo, vamos falar especificamente de uma forma um pouco mais profunda sobre Spec-Driven Development, tá? Então, conceito básico para quem nunca ouviu falar, tá? E lembrando, tá? Esses termos, ao longo do tempo, eles podem mudar, principalmente nessa era da IA, que cada dia novos termos vão aparecendo. Mas eu acredito que, independente de termo, o conceito acaba se tornando o mesmo, porque você sempre vai precisar ter uma especificação para desenvolver algo de uma forma geral, certo? Então, o que acontece? Quando a gente está falando do Spec-Driven Development, nós temos alguns pontos que são importantes, que é o quê?

**[00:46]** A ideia é que... a fonte da verdade para que o código seja gerado é o quê? A própria especificação. Então, quando eu quero, na realidade, validar o meu software, eu vou validar o meu software baseado na especificação que ele foi gerado. Então, normalmente, o que acontece? A gente sabe que a gente tem que especificar, independente do tipo de software que a gente vai fazer, mas como a gente vai trabalhar com IA? O que normalmente a gente vai precisar? Ter mais restrições, ter mais contexto e também fazer com que, muitas vezes, o código gerado tenha que refletir exatamente. Ou seja, é como se o nosso teste automatizado fosse feito contra a nossa especificação.

**[01:37]** Então... O ponto importante aqui é que as equipes, independente se é área de produto, junto com a área de desenvolvimento, elas vão escrever um contrato claro do comportamento desejado e eles vão usar esse contrato para orientar e fazer as implementações, inclusive testar a aplicação. Então, essa aqui é a ideia principal do Spec-Driven. Eu tenho uma especificação, baseado naquela especificação, a gente tem um código. Basicamente é isso, tá? A grosso modo. O ponto é o seguinte, existem alguns artigos, eu vou compartilhar diversos artigos com vocês ao longo dos próximos capítulos, porque são muito material e você precisa ler, mas no blog do Martin Fowler, eles fizeram uma publicação especificamente da evolução do Spec-Driven Development, quando isso começou a ser gerado.

**[02:35]** Qual que eles colocaram assim como se fossem níveis de maturidade? E honestamente, eu não sei se em algum momento a gente vai chegar nesse nível de maturidade, honestamente, mas o fato é, o primeiro ponto que a gente tem que pensar é que nós temos Spec First, ou seja, a gente especifica, a especificação é criada antes do código, mas não necessariamente ela é mantida. Ou seja, ela é utilizada para protótipos e tarefas isoladas. Então, vamos imaginar que eu quero criar uma feature, vamos imaginar que eu quero criar um pedaço de um sistema. Então, o que eu faço? Eu gero uma especificação, baseado naquela especificação, o que acontece no meio dessa história, eu desenvolvo o código e eu resolvo aquela tarefa. Muito parecido com o que o Luiz Carlos colocou, que você planeja, você implementa e etc. É parecido.

**[03:29]** A grande diferença aqui nesse caso é que normalmente o nível de especificação é um pouco maior e normalmente o processo de geração da especificação é mais automatizado. Mas o ponto é que a especificação first deixa claro, mas ela não faz parte da vida do projeto. Ela trabalha ali de uma forma pontual. Eu tenho um projeto ou vou começar algo do zero, eu crio algo para fazer uma implementação e aí eu gero uma feature baseada em uma especificação. Isso aqui é muito comum de acontecer. Às vezes você tem um sistema, quer desenvolver uma feature, você consegue gerar a especificação dessa feature, medir para a IA gerar e você não vai manter isso ao longo do tempo. Agora... Aqui a coisa começa a ficar mais interessante, que na realidade é o nível que provavelmente nós vamos chegar aqui nesse capítulo, que é o quê?

**[04:26]** A especificação é ancorada, ou seja, ela é mantida junto com o código, validada com os testes, ou seja, o sistema que evolui ao longo do tempo é mantido junto com o código. Significa o quê? Que eu posso ter um sistema inteiro que eu quero criar e ao longo da vida desse sistema eu vou tendo essas especificações e que a passo a passo ele vai construindo feature por feature, mas vamos dizer, a documentação, aquele bundle de documentação, ele é persistido ao longo do tempo. Existem diversos desafios para a gente chegar nesses aspectos porque os projetos eles desviam.

**[05:13]** As decisões acabam mudando e as documentações, ao longo do tempo, elas começam e podem ficar contraditórias. Então manter essas documentações extremamente sem ambiguidades é algo que, na minha opinião, é quase que impossível. Por outro lado, somente de você ter a linha do tempo do que foi construído desde o início, feature 1, feature 2, feature 3, e vai seguindo os gráficos das dependências dessas features, as coisas vão ficando muito claras. E quanto mais clareza a IA tem, mais esperta ela vai ficar em relação a entender, a linha do tempo ali do projeto. Obviamente que a gente vai falar disso também, que cada dia mais os nossos modelos estão ficando mais inteligentes e muitas vezes a gente não precisa chegar num nível de granularidade tão grande em determinada documentação, porque ele vai ter um poder tão grande de inferência que ele vai conseguir desenvolver mesmo assim.

**[06:10]** Mas o ponto é que a gente vai fazer com que a especificação ela... fique ali atrelada ao longo do projeto, tá? E aqui é um nível mais hard, como que eu posso dizer para você, que é chamado Spec as Source. Isso significa que a especificação é o único local onde você vai editar. O código que é gerado a partir dela nunca vai ser modificado na mão. Ou seja, basicamente, eu fiz uma especificação, rodo o software gerado e eu não faço... ajuste nenhum. Na realidade, eles colocam até exemplos do tipo código gerado automaticamente, não modifique. É basicamente isso que acontece. Como que eu, pessoalmente, encaro isso? Nós vamos chegar lá, e a gente chega lá, hoje eu já não programo mais, eu já não coloco mais a mão no código, mas eventuais ajustes eu acabo fazendo.

**[07:10]** Organizar a variável de ambiente, fazer um negócio para lá, fazer um negócio para cá. Mas realmente, codificar em si, chegar e falar if, colocar a mão no código, etc., isso eu já não faço mais. Então, se a gente coloca isso como spec é source, depende muito do nível de interpretação. Eu acredito que o nível de interpretação que eles colocam aqui é o aspecto de que realmente eu tenho ali um monte de especificação, don't enter, gera o código. Quero mudar, mudei a especificação, foi lá, mudou o código. Mais ou menos isso ali. É como se fosse um editor de especificação cuspindo o código. A gente está um pouco nesse momento, porém, eu acho que chegar a isso de forma completamente plena vai demorar ou não vai ser assim algo tão...

**[07:57]** ao pé da letra como eles colocaram. Mas faz muito sentido porque hoje você já não programa mais. Desenvolver em si, colocar a mão no código é algo que cada vez menos, cada vez mais, cada vez menos a gente vai fazer. Legal? Para esse vídeo não ficar muito grande, eu vou cortar aqui e a gente continua aí.

---

← [Introdução a SDD](../m02-sdd-fundamentos/fc09-m02-a01-introducao-a-sdd.md) · [Pontos importantes sobre SDD](../m02-sdd-fundamentos/fc09-m02-a03-pontos-importantes-sobre-sdd.md) →
