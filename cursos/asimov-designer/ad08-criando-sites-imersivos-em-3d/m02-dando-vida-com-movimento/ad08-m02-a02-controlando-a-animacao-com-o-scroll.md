---
tipo: aula
curso: "AI Designer"
disciplina: "Criando Sites Imersivos em 3D"
modulo: "Dando vida com movimento"
aula: 2
titulo: "Controlando a animação com o scroll"
duracao: "03:20"
status: transcrita
conteudo_id: 84680
video_id: "287c7a9c-7b89-4244-9748-4276f6d46d65"
temas: []
---

# Controlando a animação com o scroll

[AI Designer](../../00-ai-designer.md) › [Criando Sites Imersivos em 3D](../ad08-criando-sites-imersivos-em-3d.md) › [Dando vida com movimento](ad08-m02-dando-vida-com-movimento.md)

← [Animações na ordem certa](../m02-dando-vida-com-movimento/ad08-m02-a01-animacoes-na-ordem-certa.md) · [Profundidade sem exagero](../m02-dando-vida-com-movimento/ad08-m02-a03-profundidade-sem-exagero.md) →

Material: <https://3d-arquiteto.vercel.app/material>

## Transcrição

**[00:00]** Agora a gente chega em uma das peças mais importantes para construir um site imersivo, que é fazer o movimento da página controlar as animações. Sem o scroll trigger, a timeline da animação do GSAP geralmente acontece só quando carrega aquele componente, ou quando você clica em algum negócio ou um evento acontece. Com o scroll trigger, a posição da página define quando a animação começa e quando a animação termina. Então aqui agora a gente vai utilizar o nosso primeiro prompt dessa aula, que vai estar disponível no material do curso de vocês. E o prompt é, atue como especialista em GSAP e animações acionadas por scroll. Preciso registrar o plugin scroll trigger e configurar o primeiro gatilho de rolagem para animar um componente. Então eu quero o primeiro trigger básico, eu quero que ele crie uma animação associada a um card, utilizando a propriedade scroll trigger, definindo o trigger, que vai ser o elemento acionador, e o start e o end, que vai ser a posição exata de onde vai começar e aonde vai terminar.

**[00:50]** Quero também um modo de depuração, para vocês conseguirem visualizar o que está acontecendo. E eu também quero um comportamento de disparo, mostrar como usar a propriedade toggle actions para controlar o que acontece quando o usuário entra e sai da página. Então é só dar enter e esperar a inteligência artificial trabalhar. Pronto, a IA já terminou de editar aqui para a gente e agora eu vou mostrar para vocês o resultado. Então aqui do lado a gente consegue ver que a IA colocou aqui o scroller end e o scroller start. Então exatamente onde está aqui a nossa barrinha aqui do scroll, é justamente aonde vai ter as animações. Então aqui, start e end. Então aqui é só a gente scrollar que a gente vai conseguir ver as animações. Fiz o scroll, já apareceu isso aqui.

**[01:35]** Então isso é uma das funcionalidades do scroll trigger, mas a gente consegue otimizar ainda mais isso aqui. E agora então a gente vai utilizar o scrub. Com ele o progresso da animação vai acompanhando o scroll. Se o usuário vai descendo, a animação vai avançando. Se o usuário vai subindo de volta, a animação vai voltando. E esse vínculo é o que permite criar animações que fazem parecer parte da navegação. Então agora eu vou utilizar o segundo prompt, que também vai estar no material, que é o seguinte. Crie um exemplo de código e me ajude a estruturar o seguinte. Conexão com scroll, o scrub, que é para ele fazer o progresso da animação conforme a gente scrolla. Quero também um exemplo de fixação na tela, ou seja, conforme a gente scrolla a página vai ficar presa em algum lugar e vai acontecer alguma animação ali conforme a gente vai scrollando. A fixação na tela, que também vai manter uma seção travada na tela enquanto a sequência vai acontecendo aquela animação.

**[02:22]** Também vou pedir um caso de uso narrativo para estruturar um cenário de apresentação com etapas, para a gente entender ainda mais o poder do scroll trigger. E aqui eu só vou pedir para ele configurar o scroll e definir o ponto de partida e o ponto de término também. Então é só a gente dar ENTER aqui e esperar ir a trabalhar. Então agora chegou a hora da gente ver o que a IA fez. Então aqui no resultado que a IA nos trouxe a gente já consegue ver algumas animações. Essa aqui é a pin, ou seja, ele travou a tela em algum lugar e a gente consegue fazer a animação conforme a gente vai scrollando. A diferença disso aqui para o scroll scrub é que essa aqui fica travada e o scroll scrub, que é o que está aqui embaixo, ele não fica travado e conforme a gente vai scrollando a animação ou vai para frente ou vai para trás. Na próxima aula então a gente vai utilizar os conceitos que a gente acabou de aprender aqui para criar efeitos ainda mais sofisticados, como é o caso do parallax e os reviews de texto e imagem.

**[03:13]** Justamente para dar mais profundidade para o nosso site, sem parecer que cada bloco é um festival de animações.

---

← [Animações na ordem certa](../m02-dando-vida-com-movimento/ad08-m02-a01-animacoes-na-ordem-certa.md) · [Profundidade sem exagero](../m02-dando-vida-com-movimento/ad08-m02-a03-profundidade-sem-exagero.md) →
