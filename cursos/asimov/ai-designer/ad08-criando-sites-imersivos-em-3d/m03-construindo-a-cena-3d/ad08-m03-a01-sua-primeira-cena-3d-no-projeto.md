---
tipo: aula
curso: "AI Designer"
disciplina: "Criando Sites Imersivos em 3D"
modulo: "Construindo a cena 3D"
aula: 1
titulo: "Sua primeira cena 3D no projeto"
duracao: "07:02"
status: transcrita
conteudo_id: 84685
video_id: "f575135f-45c7-4ef5-843d-0742e8464cfd"
temas: []
---

# Sua primeira cena 3D no projeto

[AI Designer](../../00-ai-designer.md) › [Criando Sites Imersivos em 3D](../ad08-criando-sites-imersivos-em-3d.md) › [Construindo a cena 3D](ad08-m03-construindo-a-cena-3d.md)

← [Transformando seções em uma narrativa](../m02-dando-vida-com-movimento/ad08-m02-a04-transformando-secoes-em-uma-narrativa.md) · [Escolhendo e gerando o modelo certo](../m03-construindo-a-cena-3d/ad08-m03-a02-escolhendo-e-gerando-o-modelo-certo.md) →

Material: <https://3d-arquiteto.vercel.app/material>

## Transcrição

**[00:00]** Quando um objeto 3D aparece no navegador, tem um monte de coisa acontecendo por trás. A gente precisa de um espaço, de uma câmera, de uma iluminação, tudo apontado para esse objeto. E nessa aula a gente vai conhecer todas as peças que são necessárias para a gente poder construir a nossa primeira cena em 3D. O objetivo vai ser colocar um objeto simples numa cena 3D e entender como que funciona a câmera, a iluminação, a locomoção, a escala, e também como que tu faz para renderizar o objeto 3D dentro do teu site. Então a gente vai utilizar o React 3 Fiber com o Astro. Essas ferramentas permitem que a gente utilize o 3DS junto com o componentes React. Então a primeira coisa que a gente vai fazer aqui vai ser pedir para ia instalar para a gente o 3DS e o React 3 Fiber. Pronto, agora que as dependências já foram instaladas, a gente vai criar o nosso primeiro componente com experiência 3D.

**[00:45]** Então dentro do nosso componente 3D, a gente vai utilizar o Canvas que vai preparar o nosso renderizador, a cena e a iluminação, além do objeto 3D. E aí depois disso a gente vai incluir esse componente que a gente acabou de criar dentro da nossa página utilizando o Island do Astro. E agora eu vou jogar para IA o primeiro prompt que de fato vai fazer um objeto 3D para a gente poder visualizar e entender como funciona. Esse prompt vai estar disponível no material para vocês e ele basicamente vai pedir para utilizar as ferramentas que eu pedi para instalar agora. Ele já vai utilizar o Astro Island para já ficar otimizado esse nosso componente. Esse prompt aqui também pede para ele criar uma nova página para a gente poder visualizar e testar todos os objetos 3D antes de ir para o nosso site de verdade. E ele já vai criar alguns objetos 3D por conta própria, como por exemplo o cubo, pirâmide e etc. Pronto, a IA já terminou de escrever o nosso código e ela então já criou a nossa nova página que é a barra exemplos.

**[01:36]** Então se a gente vier aqui no nosso site e colocar o barra exemplos, a gente vai ver os nossos primeiros objetos 3D funcionando na nossa tela. Então aqui a gente já consegue movimentar a câmera e a gente já consegue ver o cubo, conseguimos ver a esfera, a pirâmide, o cilindro, o donut e também o cone. Então todos esses objetos aqui a IA já consegue fazer de forma automática para você sem precisar baixar nenhum modelo 3D. Mas é óbvio que esses modelos aqui são simples. O intuito dessa aula é te ensinar a controlar a câmera, a iluminação, o material do componente e também como criar seus primeiros componentes utilizando 3D. Um pouquinho mais pra frente é que a gente vai começar a utilizar modelos 3D de verdade e criar os nossos próprios usando a IA. E agora que a gente já viu que a IA consegue criar alguns objetos 3D simples aqui pra gente, a gente tem que aprender como que controla a câmera, a iluminação, o material do objeto e como que a gente faz para a IA colocar o objeto na posição certa, na hora certa no nosso site.

**[02:31]** E agora entra o nosso segundo prompt. Esse prompt vai ser bem simples também. Ele só vai pedir pra IA colocar um objeto 3D na nossa página e a gente vai conseguir controlar a câmera, a iluminação, o material e a posição do objeto. Depois que a gente movimentar o objeto do jeito que a gente quer, a gente vai poder copiar o prompt que ele mesmo vai nos dar e a gente vai pedir pra IA transformar aquela posição, aquela iluminação, aquele elemento como o principal pra carregar primeiro. Pronto. A IA já terminou e ela gerou uma nova rota pra gente chamada estudos. Então aqui a gente tem toda a nossa cena 3D e como que a gente configura esse nosso objeto que ela criou pra gente. Então a primeira coisa que a gente consegue controlar aqui é a iluminação.

**[03:17]** Então a gente pode selecionar a Direction Light, que é a principal mesmo, é a padrão, e a gente consegue modificar a cor dessa luz, por exemplo. Então eu poderia deixá-la vermelha, posso deixá-la roxa, enfim, vou deixá-la branca porque fica melhor da gente entender. A gente consegue alterar a intensidade da luz, a gente consegue alterar a posição da luz, que daí vai gerar sombra dependendo do ângulo. A gente consegue alterar o eixo Y, então aqui a gente consegue até ver a iluminação ali onde é que ela tá. Essa bolinha aqui é a nossa iluminação e a gente consegue também usar o Z, que é a profundidade. A gente também pode trocar pra Spot Light, que daí seria uma luz mais de foco. A gente consegue também a Point Light. A gente também tem a Ambient Light, que daí seria uma luz de ambiente.

**[04:08]** Que daí ela até afeta muito mais o nosso material ali, a gente nem consegue entender aonde tá terminando e onde tá acabando. Mas enfim, vamos deixar essa iluminação direcional mesmo, eu só vou jogar ela lá pra cima. Perfeito. E a gente também consegue selecionar o material, a gente pode colocar esse PBR, a gente consegue alterar a cor do nosso objeto. A gente consegue adicionar rugosidade, então dependendo da rugosidade ele vai interagir mais ou menos com a luz. A gente também tem a metalicidade, que daí vai ser o nosso reflexo. Aí a gente tem também como colocar um PBR Plus, então aqui ele vai ter também a possibilidade de a gente colocar um verniz nele. Quanto mais verniz, mais ele vai refletir. Quanto menos verniz, mais fosco ele vai ficar. A gente também pode colocar uma especular. A gente pode colocar essa outra aqui, que até parece um shader, ela parece meio desenho animado.

**[05:00]** Ou sem luz, que daí ela não interage em nada com a luz, ela só vai aparecer ou desaparecer dependendo da luz. Se tu deixar a luz bem fraca, esse objeto vai sumir. Mas enfim, vamos deixar esse PBR Plus, que eu gostei da ideia do verniz, eu vou colocar 0.25 de verniz. E tá pronto. Essa é a configuração do material do nosso objeto e da luz que eu quero que interaje com o objeto. Então a gente vai copiar esse prompt e é só jogar na IA. E a gente vai também tirar um print da configuração do material. Que ela esqueceu de copiar o prompt, mas o print já vai servir. E ajuste o material de acordo com o print. Então esse aqui é o nosso objeto antes de eu ter jogado o prompt ali pra IA. E pronto, a IA já alterou ali então. Esse aqui é como ficou, se eu der um refresh, presta atenção exatamente nos valores aqui.

**[05:48]** Se eu der um refresh, esses valores já são padrão. Ou seja, a IA já entendeu que é assim que eu quero que a minha cena se comporte. Então agora a gente vai controlar a câmera, que é o nosso segundo passo. Se eu clicar no C e colocar a setinha pra direita ou esquerda, eu consigo controlar o ângulo da câmera. Seta pra cima e seta pra baixo eu consigo controlar também o ângulo da câmera. Se eu clicar na letra Q eu desço a câmera, se eu clicar na letra E eu subo. E se eu clicar o W eu dou zoom e o S eu tiro o zoom. E pronto, como o objetivo aqui é só ensinar pra vocês como que a gente pode controlar a câmera, o material e a luz por exemplo. Eu vou deixar assim, então agora eu vou clicar aqui em copiar prompt. E é só eu jogar aqui na IA a posição que eu quero que a minha câmera fique. E aí é só eu jogar o prompt ali que eu acabei de copiar aqui na IA. E automaticamente ela vai atualizar esses valores pra ser os padrões do nossa cena.

**[06:37]** Agora se eu der refresh aqui a gente vai ver que a câmera vai começar nessa mesma posição. E pronto. Na próxima aula então a gente vai conhecer algumas ferramentas pra escolher o nosso modelo 3D. A gente vai entrar no Sketchfab e achar algum modelo pra colocar na nossa página. A gente também vai utilizar o Triple AI pra gerar um modelo 3D próprio. E a gente vai utilizar todos esses conhecimentos que a gente aprendeu nessa aula de iluminação, material e posição da câmera pra controlar toda a nossa cena 3D com os objetos reais.

---

← [Transformando seções em uma narrativa](../m02-dando-vida-com-movimento/ad08-m02-a04-transformando-secoes-em-uma-narrativa.md) · [Escolhendo e gerando o modelo certo](../m03-construindo-a-cena-3d/ad08-m03-a02-escolhendo-e-gerando-o-modelo-certo.md) →
