---
tipo: aula
curso: "AI Designer"
disciplina: "Site 3D do Redbull com Three.js e GSAP (projeto)"
modulo: "Projeto Completo"
aula: 5
titulo: "Aula 5 – Criando backgrounds animados"
duracao: "06:26"
status: transcrita
conteudo_id: 79854
video_id: "4224bf1d-2330-4a15-949f-19011af29811"
temas: []
---

# Aula 5 – Criando backgrounds animados

[AI Designer](../../00-ai-designer.md) › [Site 3D do Redbull com Three.js e GSAP (projeto)](../ad09-site-3d-do-redbull-com-three-js-e-gsap.md) › [Projeto Completo](ad09-m01-projeto-completo.md)

← [Aula 4 – Criando as primeiras animações com GSAP](../m01-projeto-completo/ad09-m01-a04-aula-4-criando-as-primeiras-animacoes-com-gsap.md) · [Aula 6 – Reaproveitando componentes](../m01-projeto-completo/ad09-m01-a06-aula-6-reaproveitando-componentes.md) →

Material: <https://redbull-3d-asimov.vercel.app/material>

## Transcrição

**[00:00]** Agora então a gente vai criar a nossa penúltima dobra, a gente vai fazer essa latinha se expandir e vamos aplicar algumas animações diferentes no background. Então pra começar eu vou abrir um novo chat aqui e eu vou pedir o seguinte, crie a próxima dobra. A latinha deve aumentar e ficar centralizada na tela. Além disso, escreva o sabor do energético centralizado atrás da latinha. Perfeito, vamos esperar a IA terminar de fazer isso aqui e vamos ver o resultado. Enquanto a IA vai trabalhando aqui, eu já vou mostrar pra vocês como que a gente vai fazer as animações do background. O site da onde vai vir a inspiração vai ser esse aqui e eu achei uma animação muito interessante no background dessa página.

**[00:45]** Essa vai ser a animação que eu vou querer recriar. Claro que eu vou fazer um pouco diferente, mas eu quero algo parecido. Pra descobrir como que eles fizeram essa animação, eu cliquei F12 e eu fui mexendo por aqui pra descobrir o que que tinha nessa página. E pra descobrir como eles fizeram essa animação aqui no background, eu abri o F12 e comecei a explorar o que que tinha de arquivo aqui dentro. E eu pesquisei a VIF e eu encontrei essas imagens aqui. E isso aqui é justamente o que tá tendo na animação lá do fundo. É uma imagem com um filtro de animação em cima e é isso que a gente vai tentar recriar. Mas pra cada fundo eu preciso que siga de acordo com o sabor do energético. Então a outra coisa que a gente vai fazer vai ser gerar as cores que a gente vai precisar pra esse background. E pra isso a gente vai fazer o seguinte.

**[01:30]** Perfeito, então o que que a gente vai fazer com essas imagens aqui? A gente vai salvar ela e a gente vai abrir uma aba aqui no GPT. A gente vai jogar essa imagem que a gente acabou de salvar e a gente vai verificar quais são os sabores que a gente tem. Como eu já tenho todas as imagens que eu preciso, eu vou mostrar pra vocês como que eu fiz elas. E vocês vão poder replicar pro projeto de vocês, pras cores que vocês escolheram. A primeira coisa que a gente vai fazer é baixar qualquer extensão que seja capaz de pegar a cor que tá aparecendo na tela. A extensão que eu tô utilizando é essa ColorZilla aqui, vocês podem adicionar no Chrome de vocês. E aí é só apontar pra cor que vocês querem pegar. No meu caso é essa aqui. E tem um código aqui nessa cor. A gente vai pegar esse código, vai jogar aqui no GPT e vai pedir. Recrie essa imagem, mas seguindo essa cor.

**[02:19]** Só deixa eu jogar a cor pro final. E vou ativar a ferramenta então de criar a imagem. E vou dar Enter. Enquanto ela vai gerando aqui, vamos ver o que a Iá já nos respondeu. Ela já fez ali o que eu tinha pedido. Vamos ver o resultado então. A Iá então já fez a próxima dobra, vamos ver o resultado. Conforme eu vou scrollando aqui, ela não estragou o que tava antes. E aqui tá a nossa próxima dobra, trazendo o nome desse sabor e a garrafinha centralizada. Agora o que que a gente precisa? Eu quero que essa garrafinha seja na diagonal, então eu vou pedir. Nessa nova dobra. Pode deixar a latinha na diagonal. Eu vou voltar ali no GPT pra ver o resultado da nossa imagem. Então, ele de fato conseguiu criar a nova versão daquele background com a cor do sabor que eu pedi. Perfeito. Aí vocês vão fazendo isso com os sabores que vocês baixaram, que vocês colocaram no projeto de vocês.

**[03:07]** E aí é só baixar essa imagem e depois importar pro projeto de vocês. Que é o que eu vou fazer agora enquanto a Iá vai trabalhando ali. No caso ela já terminou, mas antes de eu mostrar o resultado eu só vou jogar aqui pro projeto. Todas as imagens que a gente vai utilizar no background. E vai ser bem simples, tá? Aqui na pasta The Assets eu vou colocar mais uma pasta que vai ser Backgrounds. E ali eu vou jogar todos os meus backgrounds. Perfeito. Agora a gente pode ver ali o resultado. Então, deu fato, colocou a latinha ali na diagonal. Só deu um bugzinho que a latinha ficou na diagonal ali também. Mas, eu até achei mais interessante, então eu vou deixar assim. Foi um bug que veio pra ajudar. Beleza. Agora a gente vai criar então o nosso background. No background, ao invés de colocar a cor estática do sabor, pode colocar o background referente ao sabor.

**[04:02]** E aí eu vou colocar ali, então, todas as imagens que eu coloquei. Notem que eu nomeei cada background de acordo com o nome de cada sabor. Recomendo que vocês façam isso também até pra Iá conseguir fazer de forma mais fácil. E eu vou reforçar apenas nessa nova dobra. Perfeito. Agora é só esperar a Iá trabalhar. Beleza, vamos ver o resultado. E aqui então ele já nos trouxe o background. Vamos ver se ele não mexeu em mais nada. Beleza. Aqui continua a mesma coisa. É isso aí. Agora a gente vai criar então a nossa animação do background. Consegue colocar uma animação contínua de distorção afetando esse background.

**[04:48]** Apenas o background. E agora é só esperar a Iá trabalhar novamente. Perfeito. Vamos ver ali o resultado. E confesso que eu não estou conseguindo ver. Ah tá. Agora eu consigo ver. Mas eu quero algo ainda mais marcante. Vou pedir pra ele deixar mais visível a animação. Pode deixar mais visível a animação. Tô achando muito suave. E agora é só esperar a Iá trabalhar novamente. Perfeito. Já fez a modificação. Agora sim tá algo legal. É algo que eu quero que permaneça aqui no nosso site. Agora o que que eu quero? Eu quero que conforme eu for scrollando aqui a latinha vai girando e vá trocando de sabor. E trocando background. Agora conforme eu vou scrollando a latinha deve ir girando e trocando de sabor.

**[05:41]** Nome do sabor e cor do background. Confeite. É isso. E eu só vou lembrar de ser uma pina de section pra garantir que vai ficar travado ali até terminar todos os scrolls. Essa é uma stick section. E agora é só dar enter e esperar a Iá trabalhar. Pronto. Vamos ver o resultado. Deixa eu dar um refresh. Perfeito. Ok. Exatamente. Era exatamente isso que eu queria. Perfeito. Agora então só falta a nossa última dobra. Aonde a última latinha vai descer e vai nos mostrar a última frase que é Red Bull te dá asas.

---

← [Aula 4 – Criando as primeiras animações com GSAP](../m01-projeto-completo/ad09-m01-a04-aula-4-criando-as-primeiras-animacoes-com-gsap.md) · [Aula 6 – Reaproveitando componentes](../m01-projeto-completo/ad09-m01-a06-aula-6-reaproveitando-componentes.md) →
