---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Conceitos básicos"
aula: 1
titulo: "Introdução"
duracao: "04:48"
status: transcrita
conteudo_id: 5940
video_id: "50300675-3e6e-4ba6-96c4-bb040d34c80e"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Conceitos básicos](f333-m01-conceitos-basicos.md)

[Memória, Threads e Goroutines](../m01-conceitos-basicos/f333-m01-a02-memoria-threads-e-goroutines.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Aqui é o Wesley da Code Education e seja muito bem-vindo a mais um módulo aqui no nosso curso de microserviços. E hoje especificamente a gente vai falar de Golang, tá? Mas por que que a gente vai falar hoje dessa linguagem e alguns aspectos de como que ela funciona por baixo dos panos? O que que acontece é o seguinte, na nossa solução de microservi, a gente tem o nosso micro serviço, vamos dizer assim, principal, do domínio principal da área de vídeos, tá? Ou seja, esse micro serviço de catálogo de vídeos recebe, é feito o upload dos vídeos desse camarada num servidor, legal? Porém, esse vídeo não está pronto para ser lido na web.

**[00:47]** Ele não está necessariamente pronto para a galera da Play. Ele não está no formato adequado, que normalmente é o formato MP4. A nossa ideia é deixar isso de uma forma muito mais leve e muito mais adequado para os formatos atuais que os navegadores conseguem ler bem. Que nesse caso é o MPEG-DASH que a gente vai trabalhar. Legal? Para isso, a gente vai trabalhar com a Golang. Assim que um vídeo for feito, o upload de um vídeo, esse nosso microserviço desenvolvido em Gol vai pegar esse vídeo, vai fragmentar, transformar esse vídeo em MPEG-DASH e vai devolver ali para o servidor para que o catálogo de vídeo consiga reproduzir, beleza? Porém, o que que acontece, tá? A linguagem Go, ela é extremamente eficiente, extremamente rápida, extremamente divertida e, de forma geral, ela é simples, ok?

**[01:47]** simples, ok? Mas existem alguns pontos estratégicos, vamos dizer assim, que a gente vai ter que utilizar durante esse micro serviço, que eu quero que você entenda os conceitos, né? Eu sou um cara que eu gosto muito de conceito, para que você não fique chutando comandos e tentando adivinhar o que está acontecendo, eu quero que você entenda as coisas um pouquinho por baixo dos panos, ok? O que eu espero de você nesse momento que está vendo esse vídeo? Que você já tenha uma noção básica de Go, ou seja, eu quero que você já saiba a sintaxe do Go, os principais elementos da linguagem, como é que ele trata variáveis, como é que ele trata constantes, os slides, os maps, as structs, ok? E também um pouquinho de channels, legal? Então eu quero que você tenha esse conhecimento básico, você não precisa ser um expert, mas eu preciso que você saiba disso como um pré-requisito, porque é a partir daí, pensando nisso, que a gente vai começar a desenvolver esse microserviço, legal?

**[02:41]** Mas, do que a gente vai falar especificamente aqui nesse vídeo? O que eu vou explicar pra você? Eu quero falar um pouquinho sobre memória, ok? E como que o Go trabalha com memória, como que ele aloca memória. Eu não quero ir muito, ok, em baixo nível, falando que ele trabalha com alocador parecido com o TC Maloc, que foi feito pelo Google e etc. Mas, ok? Eu quero que você entenda alguns aspectos fundamentais pra gente falar sobre concorrência e paralelismo. Isso vai ser fundamental pra que a gente consiga trabalhar com o Go, especificamente nessa solução do encoder dos vídeos, ok?

**[03:31]** Então tudo que eu for falar aqui para você hoje vai ser focado em memória, ok? E como que a gente trabalha com paralelismo, como é que funciona a concorrência e como que o Go trabalha com tudo isso. Então preste muito bem atenção, entenda, você não precisa decorar tudo, mas eu preciso que você tenha uma ideia pra você se ligar o quão bom o Gol é, beleza? Então vamos começar do começo, lembrando, eu vou falar a parte de paralelismo, a parte de memória de uma forma extremamente superficial, legal? mas vale a pena porque eu sei que nem todo mundo teve oportunidade de fazer, por exemplo, ciência da computação, conseguiu estudar a parte de sistemas operacionais e coisas desse tipo, ou seja não tem essa base de entender como é que a gente trabalha com memória no mundo real.

**[04:26]** Legal? Então, a gente vai falar disso. A gente vai falar sobre memória, paralelismo, concorrência e como que o Gol trata tudo isso. Beleza? A gente vai falar disso especificamente no próximo vídeo. Isso aqui era apenas a nossa introdução. Então, bora lá.

---

[Memória, Threads e Goroutines](../m01-conceitos-basicos/f333-m01-a02-memoria-threads-e-goroutines.md) →
