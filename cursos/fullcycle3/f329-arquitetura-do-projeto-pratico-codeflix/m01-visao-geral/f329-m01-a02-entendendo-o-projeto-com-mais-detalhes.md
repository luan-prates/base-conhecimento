---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 2
titulo: "Entendendo o projeto com mais detalhes"
duracao: "05:36"
status: transcrita
conteudo_id: 7606
video_id: "c8d7dacf-0e78-46b4-91ae-8554fecac537"
temas: []
---

# Entendendo o projeto com mais detalhes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Introdução](../m01-visao-geral/f329-m01-a01-introducao.md) · [Decisões para os microsserviços](../m01-visao-geral/f329-m01-a03-decisoes-para-os-microsservicos.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos aí entender um pouco como é que esse nosso projeto vai funcionar, quais vão ser as nuances e os principais detalhes, de forma mais funcional realmente do que a gente vai fazer, legal? Então vamos nessa, meu povo! Seguinte, Codeflix, esse aí é o título, o nome do nosso projeto. Então o nosso Codeflix é uma espécie de uma Netflix, ele tem um serviço de assinatura pelo lado do cliente, o nosso objetivo aqui, pessoal, só para deixar bem claro, não é trabalhar com uma gateway de pagamento, a gente pode simular uma aqui, mas o nosso objetivo é fazer algum local para que o usuário se torne um assinante, a gente vai ter inclusive um microserviço específico para esse fim, legal?

**[00:52]** Um outro ponto, o que vai acontecer é que o assinante vai poder navegar num catálogo de vídeos ali e navegar nesses vídeos para ver o que ele tem ali disponível, ou seja, a gente está chamando isso de catálogo de vídeos aonde ele vai navegar. Então o cara assinou, ele vai entrar num catálogo, vai poder navegar e escolher o filme que ele vai querer assistir, legal? E falando em assistir, a gente vai ter um recurso que é o de playback de vídeos, ou seja, a gente vai ter um player ali e quando o cara der um play, obviamente a gente vai tocar esse vídeo, esses vídeos você vai perceber que eles ficam armazenados ali no cloud storage para que nós possamos fazer o download o tempo todo para fazer o playback desses caras aí, maravilha?

**[01:49]** Outra coisa bem interessante é que como a gente está trabalhando num catálogo de buscas, a nossa ideia é a gente fazer uma busca full text para nos ajudar a encontrar de forma mais assertiva os vídeos, os títulos que a gente vai ter ali para trabalhar, legal? Então essa busca aí que a gente vai fazer vai ser full text, você vai perceber que a gente vai trabalhar com um banco de dados específico exatamente para a gente fazer esse tipo de busca, bacana? E outra coisa que essa nossa aplicação vai ter que fazer é a parte do encoding de vídeo ou a transpilação ou o transcoding, da forma como você queira chamar, tá? O que isso significa?

**[02:34]** Significa que o nosso vídeo vai ser upado no nosso cloud provider de uma forma raw, de uma forma crua, ou seja, aquele mp4 gigante que a gente vai subir, porém o que acontece? Quando a gente dá play num vídeo desse, ele tem que estar, vamos dizer ali, convertido para um formato que fique melhor para ele ser visualizado ali na web, tá? Então nesse caso a gente vai fazer o processo de encoding desse vídeo, a gente vai fatiar esse vídeo em vídeos bem pequenininhos, pedacinhos bem pequenininhos, para que na hora que o camarada dê o playback ele vá abaixando essas partes bem pequenas e fique muito mais tranquilo. Então a gente vai converter esse vídeo no formato que a gente chama de mpeg-, legal?

**[03:23]** E também o que acontece? Para que nós possamos fazer todo esse processo, a gente vai ter que administrar esse catálogo de vídeos, tá? Então a gente vai precisar poder, por exemplo, subir um novo vídeo, a gente vai ter que ter cast members, ou seja, a gente vai ter um filme, né? Então nesse filme ali ele tem quem participou do filme, qual é a categoria que esse filme se enquadra, qual é o gênero que esse camarada se enquadra, então tudo isso a gente vai ter que cadastrar, além de fazer o upload desse vídeo, né? E obviamente, assim que a gente fizer o upload desse vídeo de uma forma crua, esse vídeo ele vai iniciar o processo de transpilação, que foi o que eu acabei de falar aí para você.

**[04:11]** Maravilha? E obviamente, né, a gente vai precisar também da administração de um serviço de assinatura, ou seja, o assinante da nossa plataforma, ele vai ter que assinar, e para ele assinar a gente vai ter que ter um plano ali, né? A gente vai ter que, por exemplo, quando ele contratar, a gente ter as informações do assinante para que ele possa seguir ali no processo para realizar o acesso ao nosso catálogo de vídeos e o playback ali dos vídeos que a gente vai colocar, legal? E obviamente, né, a gente vai precisar de autenticação. Então todos os nossos serviços, de forma geral, eles vão ser autenticados, e essa nossa autenticação ela vai ser integrada, então você vai perceber mais para frente que nós vamos precisar de um serviço, né, de identidade, tá?

**[05:06]** E esse serviço aí a gente vai utilizar exatamente para tomar conta desse nosso processo aí de autenticação, legal? Então no nosso próximo vídeo a gente vai falar um pouquinho sobre decisões em relação à arquitetura desse nosso projeto, falando sobre microserviços e tudo mais, mas isso aí fica no nosso próximo vídeo, espero que você tenha entendido a ideia geral do nosso projeto por aqui, maravilha? Então vamos lá no nosso próximo vídeo.

---

← [Introdução](../m01-visao-geral/f329-m01-a01-introducao.md) · [Decisões para os microsserviços](../m01-visao-geral/f329-m01-a03-decisoes-para-os-microsservicos.md) →
