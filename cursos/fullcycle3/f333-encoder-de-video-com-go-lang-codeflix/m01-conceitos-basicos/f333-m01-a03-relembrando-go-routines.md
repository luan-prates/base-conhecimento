---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Conceitos básicos"
aula: 3
titulo: "Relembrando Go Routines"
duracao: "07:40"
status: transcrita
conteudo_id: 6002
video_id: "6840ecef-e045-477e-a0ff-8b011a9e3467"
temas: []
---

# Relembrando Go Routines

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Conceitos básicos](f333-m01-conceitos-basicos.md)

← [Memória, Threads e Goroutines](../m01-conceitos-basicos/f333-m01-a02-memoria-threads-e-goroutines.md) · [Trabalhando Com Workers](../m01-conceitos-basicos/f333-m01-a04-trabalhando-com-workers.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai entrar num ponto muito importante, basicamente ainda é uma revisão, tá? Mas eu super, mas super recomendo que você faça as aulas sobre Go da School of Net, ok? Se você não tiver conhecimento sobre Go e não tiver feito essas aulas, tá? Praticamente você vai boiar na hora que eu começar a falar, beleza? Então eu super recomendo que você faça essas aulas, e daí a gente vai fazer aqui nesse vídeo, inclusive no próximo, uma pequena, tá? Mas uma pequena revisão sobre alguns aspectos que eu acho importante aqui sobre Go Routines e alguns aspectos de padrões de como que a gente vai trabalhar nessa parte desses micro serviços. Legal? Então, vamos lá, galera!

**[00:55]** Bom, pessoal, hoje, especificamente aqui nessa aula, eu quero falar um pouquinho sobre GoRoutines somente pra gente dar um passo adiante no que eu vou querer mostrar aqui no final das contas, legal? Então deixa eu trazer um exemplo extremamente simples aqui pra você, tá? Eu vou criar uma pastinha aqui na minha IDE, você pode usar a IDE que você quiser eu vou chamar essa pastinha de 1, tá? Um exemplo 1 tá? E eu vou chamar esse arquivinho aqui também de um.go. Não tem problema. O package aqui eu vou chamar de main. Legal? E aqui eu vou fazer o seguinte, somente pra ficar mais claro aqui pra você. Eu vou criar simplesmente a minha função main, que eu preciso ter ela aqui. Legal? Perfeito.

**[01:44]** E agora eu vou criar uma outra função. E essa função aqui, eu vou chamar ela de hello, onde eu vou colocar uma mensagem que vai ser uma string. E essa mensagem aqui, simplesmente, eu vou colocar assim, ó. Mensagem. MSG. Legal? E aqui eu vou colocar assim, ó. Go routing. Beleza? E depois que eu vou escrever isso, né? Que eu vou dar um print na nossa tela. O que que eu vou fazer? Eu vou pedir pra ele dormir um pouquinho, tá? Então eu vou colocar time.sleep legal? E aqui eu vou ter que colocar a nossa duration. Então eu vou colocar time.duration aqui pra gente e essa duration eu vou colocar um número randômico de inteiro e eu vou colocar esse número até mil, pode ser e depois desse camarada aqui, eu vou multiplicar esse número até mil, pode ser. E depois desse camarada aqui, eu vou multiplicar esse número pro time.second.

**[02:51]** Tá? Então, o que que eu tô fazendo aqui no final das contas, aqui pra gente, galera? Int n, na realidade, né? Beleza. O que que eu tô fazendo aqui no final das contas Eu estou imprimindo Um valor aqui Falando que é uma mensagem que eu vou passar E depois disso Eu vou esperar Um tempo randômico Vamos dizer assim As vezes o tempo vai ser maior As vezes o tempo vai ser menor E por que eu estou querendo fazer tudo isso Porque aqui eu vou querer executar as nossas funções aqui em Go. Legal? Por que eu estou querendo dizer isso? Porque eu vou chegar simplesmente colocar Go, Hello e aqui eu vou colocar Hello1. Legal?

**[03:39]** E aqui eu vou colocar Go Hello e aqui eu vou colocar Hello2. E aqui eu vou colocar hello 2. Beleza? E depois, simplesmente, eu posso colocar um time.sleep aqui também. Somente para ele demorar, para não matar o programa de cara. Eu vou colocar time.sleep. Legal? A duration 1 vezes time.seconds. Aqui para mim. Maravilha. e aqui eu vou colocar um fmt chamada normal eu quero que você entenda agora o que eu tô querendo fazer com isso aqui tá? galera, o grande ponto que você tem que se ligar tá? é isso aqui ó, eu vou comentar antes da gente chegar lá, porque eu quero fazer bem passo a passo, apenas pra gente se ligar no que tá acontecendo aqui com a gente.

**[04:34]** Eu vou pegar aqui no meu terminal e eu vou dar um go, run, 1.1 barra 1.go. E ele esperou um pouquinho, né? E apareceu aqui pra gente chamada normal. Ou seja, ele simplesmente lê essas instruções de cima pra baixo e faz a impressão aqui pra gente. Até então, galera, sem nenhum problema como qualquer programa. Agora, o grande ponto aqui é que quando eu dou um Go Hello, o que vai acontecer? Isso aqui vai abrir uma nova thread na nossa máquina. Essa thread aí é exatamente como eu expliquei anterior, é uma green thread gerada pelo próprio Go, ele não está gerando lá no kernel uma nova thread aqui para a gente, é uma thread super leve, mas o grande ponto é que isso aí deixa de ser síncrono.

**[05:28]** E passa para a gente a ser assíncrono. Ou seja, no nosso ponto aqui ele vai começar a executar essa função. Mas conforme ele vai executando essa função. Essa função aqui começa a ser executada ao mesmo tempo. Então essa que é a ideia que vai acontecer aqui com a gente. Por isso que eu coloquei o tempo, porque cada uma vai ter um tempo diferente de execução. Então, olha só. Eu vou fazer aqui um hello1. Então, vamos lá. E vou chamar novamente. Então, ele chamou aqui hello1, go routine, e apareceu a chamada normal e etc. aqui para a gente. E agora aqui, eu vou colocar uma mensagem Hello 2. Então eu vou colocar aqui, vou rodar, Hello 2 apareceu na frente, depois apareceu o Hello 1.

**[06:17]** Por que aconteceu isso aqui para a gente, galera? Simplesmente porque provavelmente o Hello 1 aqui, nesse time.sleep, demorou mais tempo para executar do que o Hello2, então o Hello2 teve o resultado impresso primeiro. Legal? Vamos rodar de novo. Hello2, vamos rodar de novo. Hello1 apareceu na frente aqui para a gente. Legal? Então esses pontos aqui são super importantes para você entender. O que eu estou querendo mostrar aqui para você, galera, é o seguinte, que todas as vezes que você chama uma GoRouteIn, esses camaradas vão rodar ali em paralelo para você. E é aí que a gente vai entrar no nosso próximo vídeo mostrando o que a gente vai querer fazer com isso.

**[07:08]** Isso aí vai ser extremamente importante para a gente trabalhar no nosso micro serviço. No nosso micro serviço a gente vai ter que trabalhar muito com essas rotinas. E se você não entender esse padrão que eu vou querer mostrar agora aqui para você, você simplesmente vai dar uma boiada. E por isso que eu quero te preparar com esses pré-requisitos, vamos dizer assim, somente pra a coisa fluir um pouquinho melhor. Beleza? Então vamos lá pro nosso próximo vídeo.

---

← [Memória, Threads e Goroutines](../m01-conceitos-basicos/f333-m01-a02-memoria-threads-e-goroutines.md) · [Trabalhando Com Workers](../m01-conceitos-basicos/f333-m01-a04-trabalhando-com-workers.md) →
