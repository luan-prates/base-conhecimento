---
tipo: aula
curso: "AI Designer"
disciplina: "Criando Sites Imersivos em 3D"
modulo: "Primeiros passos"
aula: 1
titulo: "O que faz um site parecer imersivo"
duracao: "03:49"
status: transcrita
conteudo_id: 84676
video_id: "7126e0e3-ca1a-42f2-9278-5b39d7a62dad"
temas: []
---

# O que faz um site parecer imersivo

[AI Designer](../../00-ai-designer.md) › [Criando Sites Imersivos em 3D](../ad08-criando-sites-imersivos-em-3d.md) › [Primeiros passos](ad08-m01-primeiros-passos.md)

[Preparando o terreno para o projeto](../m01-primeiros-passos/ad08-m01-a02-preparando-o-terreno-para-o-projeto.md) →

Material: <https://3d-arquiteto.vercel.app/material>

## Transcrição

**[00:00]** Bom pessoal, sejam bem-vindos a mais um curso. Aqui a gente vai construir um site diferente. Um que não pareça que seja um monte de blocos empilhados. A ideia é criar uma experiência onde o movimento, a rolagem, a profundidade e os elementos 3D vão trabalhar juntos pra conduzir a atenção de quem tá navegando. Nesse projeto eu vou ensinar a fazer um site de arquitetura, mas tu pode facilmente adaptar pro teu negócio. A ideia vai ser que enquanto tu vai rolando a página, principalmente na primeira sessão, tu vai andando pela casa. Esse é o efeito que eu vou fazer aqui pra vocês na aula. E eu sei que quando a gente olha um site cheio de elementos 3D como esse, pode parecer um pouco complexo e técnico demais pra gente conseguir fazer sozinho. Só que a lógica é muito organizada e muito mais simples do que parece. E o Astro ainda vai nos ajudar a construir uma site leve pra carregar esses elementos 3D. E é por isso que eu te recomendo assistir o nosso curso de Astro antes de começar a assistir esse curso de sites em 3D.

**[00:50]** Além do Astro, a gente vai utilizar o React, que vai entrar somente pra nos ajudar no comportamento dinâmico do 3D. E a gente vai utilizar o Gsap pra controlar as animações. E o Scroll Trigger que vai conectar essas animações com o scroll da página. E pro 3D a gente vai utilizar o 3DS conectado junto com o React TreeFiber. Eu sei que esses nomes parecem meio técnicos, mas são bem simples e tu não precisa aprender o que são cada um. A própria inteligência artificial vai saber o que fazer se tu der esses nomes pra ela. E pra encontrar e utilizar os modelos 3D nos nossos sites, a gente vai utilizar dois sites. Os dois sites são gratuitos, então basta tu encontrar o modelo que tu quer utilizar e construir teu site. O primeiro site é o Sketchfab. Nesse site tu consegue encontrar elementos como objetos, animais, carros e outros tipos de veículos, modelos inteiros de cidade e qualquer outro objeto que tu possa imaginar.

**[01:36]** Se tu quiser, por exemplo, um modelo de cubo mágico, é só digitar cubo mágico e automaticamente vai ver diversos modelos 3D utilizáveis de cubo mágico. E caso tu não encontre então o modelo que tu precisa, aí entra o segundo site que eu vou indicar, que é esse Tripo Studio. Esse site permite que ao enviar qualquer imagem pra ele, ele vai nos gerar um modelo 3D dela. Esse site já tem o plano gratuito, que já serve pra maioria dos casos. Basta tu jogar a imagem do teu objeto, aí tu pode escolher o modelo mais básico. Como a gente não quer pagar, então a gente vai utilizar o mais básico de todos. E daí pra isso é só a gente vir aqui pro 2.5 clássico. E aí aqui a gente clica em gerar modelo. Quando tu cria tua conta aqui nesse Tripo, tu já ganha aqui alguns créditos, então é só tu utilizar esses créditos que tu ganha pra conseguir criar os teus próprios modelos. A única coisa que tem que se atentar é de utilizar esse modelo aqui, o clássico, porque ele vai gastar menos créditos e tu vai conseguir fazer o download.

**[02:25]** E se tu gerar com um modelo mais avançado, além de tu gastar mais créditos aqui da tua conta, tu não vai poder fazer download. Ele exige que pro download tu tenha a conta paga. Mas se tu utilizar o modelo mais básico, tu já consegue ter, por exemplo, esse modelo 3D aqui do lápis. E a gente já consegue utilizar num site, por exemplo. Depois que tu já tem o teu modelo 3D, é só clicar em exportar e clicar aqui no botãozinho exportar. E é muito importante que vocês tentem baixar sempre o modelo GLB, que é o que melhor funciona em sites e geralmente é o mais leve também. Mas o ponto importante é que nenhuma dessas ferramentas sozinha cria uma boa experiência. Um modelo pesado de 3D, por exemplo, que fica rodando na tua página, girando o tempo todo, pode causar uma experiência muito ruim e não vai trazer aquela sensação de imersão pro site. Então ao longo do curso a gente vai montar com calma em camadas. Primeiro a gente vai organizar a base, encontrar o nosso modelo e depois a gente vai começar a mexer com 3D.

**[03:11]** A gente vai aprender a controlar e inserir os movimentos na nossa cena. E aí sim a gente vai utilizar o scroll da página pra movimentar o nosso objeto 3D, criando daí a imersão no site. Então aqui tu não precisa dominar a modelagem 3D. A gente já tem ferramentas boas que já geram o nosso modelo 3D com inteligência artificial, como é o caso do Tripo. E também a gente tem o site Sketchfab com milhares e milhares de objetos 3D que já foram criados e validados por outras pessoas. Então é só encontrar o objeto que faz sentido pro teu site. Na próxima aula a gente vai preparar o nosso projeto em Astro. A gente vai integrar o React e entender como utilizar o recurso Island do Astro. Justamente pra transformar essa experiência do 3D num site leve.

---

[Preparando o terreno para o projeto](../m01-primeiros-passos/ad08-m01-a02-preparando-o-terreno-para-o-projeto.md) →
