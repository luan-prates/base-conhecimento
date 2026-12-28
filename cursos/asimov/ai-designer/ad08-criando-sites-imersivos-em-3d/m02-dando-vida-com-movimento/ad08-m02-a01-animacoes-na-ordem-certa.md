---
tipo: aula
curso: "AI Designer"
disciplina: "Criando Sites Imersivos em 3D"
modulo: "Dando vida com movimento"
aula: 1
titulo: "Animações na ordem certa"
duracao: "05:53"
status: transcrita
conteudo_id: 84679
video_id: "2e2f5f94-f852-4366-bf9a-cb309ac225dc"
temas: []
---

# Animações na ordem certa

[AI Designer](../../00-ai-designer.md) › [Criando Sites Imersivos em 3D](../ad08-criando-sites-imersivos-em-3d.md) › [Dando vida com movimento](ad08-m02-dando-vida-com-movimento.md)

← [Preparando o terreno para o projeto](../m01-primeiros-passos/ad08-m01-a02-preparando-o-terreno-para-o-projeto.md) · [Controlando a animação com o scroll](../m02-dando-vida-com-movimento/ad08-m02-a02-controlando-a-animacao-com-o-scroll.md) →

Material: <https://3d-arquiteto.vercel.app/material>

## Transcrição

**[00:00]** Uma animação bonita pode chamar a atenção logo nos primeiros segundos, mas uma sequência bem construída pode conduzir o olhar do usuário e também contar uma história. E nesse módulo a gente vai começar então a trabalhar com o GESAP. E a primeira virada de chave é parar de pensar como um monte de efeitos separados e começar a imaginar como se fosse uma timeline. Imagina a abertura de uma página. Primeiro vai entrar o título, depois aparece um texto de apoio, em seguida o botão ganha destaque e o elemento visual se acomoda na cena. Se cada animação for disparada de um jeito independente, fica difícil controlar o ritmo, mas com uma timeline tudo passa a fazer parte da mesma sequência. Então a primeira coisa que a gente vai fazer aqui no código vai ser instalar o GESAP, que é bem simples, é só pedir para a IA instalar. Instale o GESAP. Pronto, simples assim. E agora que a IA já instalou então o GESAP para a gente, a gente vai começar a fazer algumas animações simples.

**[00:49]** E é muito importante você entender algumas nomenclaturas do uso do GESAP. A primeira nomenclatura é o FROM, que define de onde o elemento vem. O TO define aonde o elemento vai ficar. E com o FROM TO tu vai controlar esses lados de forma explícita. Então o que eu vou fazer agora? Eu vou colar um prompt aqui para vocês verem como que funciona a animação GESAP. Esse prompt vai estar disponível também no material do curso para vocês. Então, atue como especialista em animações web e front-end. Preciso animar a movimentação de um card na página utilizando o GESAP. Por favor, crie um código de exemplo e me ajude a implementar o seguinte. Métodos de animação. Demonstre a movimentação do card usando os métodos FROM, TO e FROM TO. Destacando a diferença prática entre eles para esse card. Uso de timeline. Agrupe essas movimentações em uma GESAP timeline.

**[01:35]** Encadeamento e ritmo. Demonstre como encadear os movimentos de sequência, criando sobreposição de movimentos overlap. E ajustando o ritmo utilizando o parâmetro de posição. Aqui se eu der ENTER, ele já vai nos dar um exemplo do que é o GESAP e vocês vão entender como que vocês podem adaptar isso para o projeto de vocês. Pronto, a IA já fez. Eu só vou mostrar para vocês também como que é um pouco o código disso aqui para vocês saberem como modificar depois com mais precisão. Então, ele criou para a gente esse componente AnimatedCardDemo aqui, tá? Ele criou esse código para a gente. E aqui a gente pode ver que ele já instanciou então uma timeline para a gente. E aqui ele utiliza os parâmetros FROM, TO. Ele utiliza o FROM e ele utiliza também o TO. E aqui ele também nos separou em várias ações justamente para a gente conseguir testar e visualizar o que está acontecendo no nosso site.

**[02:25]** Então, a gente vai ver agora como que ficou o resultado disso aqui. Esse aqui é o nosso site e aqui embaixo então ele colocou os exemplos de GESAP. O primeiro deles que está aqui que é a timeline completa. A timeline é justamente todo esse bloco aqui. Tudo isso aqui representa então a timeline. E a timeline nada mais é do que uma sequência de animações rodando tudo uma atrás da outra. Então, deixa eu dar play aqui para vocês entenderem o que acontece. Apareceu o card, depois apareceu a imagem, depois apareceu o botão. Isso aqui é uma timeline. O FROM então ele vem de algum lugar. O TO ele vai para algum lugar. E o FROM TO é os dois juntos. Ele foi e voltou. Outra coisa que a gente pode testar também aqui para vocês entenderem ainda mais o poder do GESAP é o EASING. Que é justamente a forma como a velocidade muda durante a animação. Um objeto que começa e termina na mesma velocidade geralmente ele tem uma cara muito mecânica.

**[03:14]** Parece que foi feito com IA. Uma curva bem escolhida dá peso, dá movimento para o site. E a intenção tem que ser escolhida muito antes de você pedir para IA. Nem todo elemento precisa saltar ou chamar atenção o tempo inteiro. Uma boa prática é começar aos poucos e ir testando, vendo o que você gosta e pedindo para IA manter aquilo que você gostou e remover aquilo que você não gostou. Então, para eu demonstrar para vocês esse outro poder do EASING eu vou colar outro prompt que também vai estar disponível aí no material de vocês. Atue como especialista em UI Animation e GESAP. Preciso refinar a física e a hierarquia de movimento do meu card para torná-lo natural e fluido, sem sobressaltos desnecessários. Siga as diretrizes para implementar o código. Curvas de EASINGS. Aplique EASINGS com personalidade, como Power To Out, Back Out e Sign In Out que são algumas animações que o GESAP nos fornece.

**[03:59]** Caso vocês queiram aprender ainda mais sobre GESAP e todas as animações possíveis de ser feitas usando essa ferramenta é só acessar esse site aqui, GESAP.com Aqui vocês vão ver vários exemplos de animações. Clicando aqui em Demos, você consegue ver algumas previews do que pode ser feito utilizando o GESAP para, sei lá, caso você queira alguma inspiração, tem aqui. E aqui em Docs, então, você vai ter toda a documentação que ensina o que você pode ou não pode utilizar no GESAP. Então, por exemplo, aqui a gente já tem a categoria EASES onde a gente pode clicar e ver todas as opções de EASES que a gente tem aqui. Então, aqui por exemplo, a gente tem o Power On Out. A animação que roda aqui na esquerda é justamente a animação que a gente pode aplicar no nosso movimento. Então, a gente tem também o Power To Out e daí você pode ir clicando, escolhendo qual animação faz mais sentido pro projeto de vocês e é só copiar esse prompt aqui e pedir pra IA instalar lá no componente que tu quer animar.

**[04:48]** Mas enfim, voltando aqui pro prompt, a gente também tem Hierarquia e Foco pra apontar o elemento principal da animação e garantir que os elementos secundários não compitam visualmente e também o Ajuste Fino de Ritmo pra criar uma timeline simples ajustando cenas e duração em intervalos. É um prompt bem simples, mas que vocês já vão conseguir testar e ver algumas animações que vocês querem ou não que permaneçam no site de vocês. Então, vou dar Enter aqui. O intuito aqui é até mostrar que o Github tem inúmeras possibilidades de animações. Então, com um pouco de criatividade, tu consegue fazer o que tu quiser no teu site. Então, aqui a IA já terminou de fazer. Vamos ver o resultado. E aqui o que ela fez foi adaptar aquele nosso bloco que antes ficava movimentando o tempo inteiro pra nos mostrar, então, as animações. Então, a gente tem a Física Orgânica, que seria isso aqui, e o Movimento Mecânico Linear, que é geralmente o que a IA faz pro padrão.

**[05:34]** Então, essa é a diferença. Olha como esse movimento aqui parece ser muito mais duro. E esse aqui já parece ter mais um peso, uma profundidade maior, parece transmitir uma energia diferente da outra. Na próxima aula, então, a gente vai conectar essas animações que a gente acabou de fazer no Scroll Trigger. Então, conforme a gente vai scrollando a página, as animações vão acontecendo naturalmente.

---

← [Preparando o terreno para o projeto](../m01-primeiros-passos/ad08-m01-a02-preparando-o-terreno-para-o-projeto.md) · [Controlando a animação com o scroll](../m02-dando-vida-com-movimento/ad08-m02-a02-controlando-a-animacao-com-o-scroll.md) →
