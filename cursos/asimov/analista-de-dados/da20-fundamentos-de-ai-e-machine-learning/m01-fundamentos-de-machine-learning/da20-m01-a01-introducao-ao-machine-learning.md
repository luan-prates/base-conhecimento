---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Fundamentos de Machine Learning"
aula: 1
titulo: "Introdução ao Machine Learning"
duracao: "06:12"
status: transcrita
conteudo_id: 1955
video_id: "e71b167e-8448-4d1c-8cf6-a018375ac963"
temas: []
---

# Introdução ao Machine Learning

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Fundamentos de Machine Learning](da20-m01-fundamentos-de-machine-learning.md)

[Como tirar suas dúvidas?](../m01-fundamentos-de-machine-learning/da20-m01-a02-como-tirar-suas-duvidas.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Sejam todos bem-vindos ao curso de Conceitos Fundamentais em Inteligência Artificial e Machine Learning, aqui da Asimov Academy. É um grande prazer ter recebendo todos vocês aqui para esse curso que eu estruturei para dar as bases necessárias para que vocês compreendam o que esses modelos e essas técnicas são capazes de fazer hoje em dia, entendam os conceitos que regem cada um deles e eu já trabalho há mais de 5 anos com esses modelos, aplicando Machine Learning e Ciência de Dados e no mercado financeiro, que é onde eu fiz carreira. E depois de toda essa experiência, já testando diversos modelos, tentando combinações diferentes e tem uma bagagem muito grande que eu posso passar para vocês aqui nesse curso.

**[00:45]** Quando eu comecei a estudar Machine Learning, meu aprendizado foi muito fracionado. Eu aprendi um pouco em um livro, um pouco em algum blog, um pouco em fóruns, então eu não tive uma estruturação muito clara. E quando eu construí esse curso, eu tentei colocar da forma que hoje eu vejo a coisa, onde cada coisa está no seu lugar. Eu gostaria muito de ter acesso a esse curso no começo, quando eu comecei a aprender, porque durante muito tempo eu percebia que eu tentava aprender alguma coisa, mas faltavam alguns conceitos básicos que eu não tinha aprendido na hora certa. Então esse curso vai ser bem curto, ele não vai ser tão profundo quanto os outros, a gente não vai falar muito sobre matemática ou os modelos em si, mas sobre os conceitos das coisas. Então ele é recomendado também para vocês que já têm algum contato com Machine Learning, mas sentem que tem alguma lacuna no aprendizado. Então ele vai ser um nivelador, um ponto de partida onde depois que todo mundo tiver feito esse módulo, a gente vai poder discutir conceitos mais avançados, a gente vai poder discutir matemática ou as técnicas em si, o funcionamento por trás delas, porque a gente garantiu que os conceitos primários foram bem estabelecidos.

**[01:45]** Antes de começar a fazer definições sobre o que é Machine Learning, o que é inteligência artificial, qual é a diferença entre elas, na verdade tudo isso aqui faz parte de um mesmo conjunto, e se vocês pararem para perceber, muito da nossa vida já foi transformada recentemente por algoritmos inteligentes. Hoje em dia a gente convive com eles, muitas vezes vocês nem percebem, mas ele está aí no celular de vocês o tempo inteiro, tem muitos algoritmos que estão funcionando aqui, reconhecimento facial, de reconhecimento de fala, de pesquisas inteligentes, que na verdade estão utilizando técnicas de inteligência artificial, e na verdade a nossa sociedade hoje, essa é uma área que está em constante transformação, nos últimos anos a gente teve um aumento expressivo dos trabalhos publicados e técnicas desenvolvidas, então o mercado de inteligência artificial e Machine Learning, ele está em constante crescimento, eu acho que daqui para frente só cresce mais, oportunidades de emprego para quem domina bem essas áreas só crescem e profissionais vão ser muito bem remunerados, porque é uma área que exige um conhecimento técnico bem avançado, não é tão simples.

**[02:49]** A gente tentou construir esse material para dar as bases para que vocês possam depois pleitear vagas que peçam Machine Learning e inteligência artificial, então vou dar para vocês alguns exemplos de onde isso já é aplicado no dia a dia de hoje. A gente tem aplicações de Machine Learning em áreas médicas, tem muitos projetos sendo feitos com detecção de doenças, detecção de sintomas e tentar ligar com que doença alguns pacientes têm em áreas médicas. A gente tem algoritmos sendo utilizados para fazer economia em empresas, em grandes fábricas, na parte de consumo de energia, então a gente consegue imputar em alguns modelos inteligentes para que eles consigam detectar momentos onde vale a pena reduzir algum consumo, aumentar algum consumo em função da demanda por energia.

**[03:34]** Sistemas de navegação inteligente, a gente já tem projetos de carros autônomos sendo testados e mesmo o Google, por exemplo, quando a gente usa rotas do Google, o Google Maps, ele usa algoritmos de inteligência artificial para nos dar os melhores caminhos. Todos os serviços de streaming, como por exemplo Netflix, Spotify, daqui a pouco até o Amazon Prime, ou mesmo o sistema de recomendações em sites quando a gente tenta fazer alguma compra, eles recomendam produtos para a gente baseado nos nossos perfis, nos nossos dados e tentam encontrar padrões que melhor se adequam a gente. Então ele vai dar sugestões muito boas de filmes ou de músicas ou mesmo de produtos que a gente quer comprar e tudo isso hoje em dia é feito usando inteligência artificial. Eu tive uma grande experiência e ainda tenho utilizando no mercado financeiro de diversas formas diferentes para montar carteiras de investimento com desempenho superior a médio do mercado, desenvolver estratégias de trading automatizadas, detectar e entender padrões de estado de mercado.

**[04:31]** Tem muitas formas diferentes que eu já utilizei no mercado financeiro e vou tentar compartilhar um pouco com vocês aqui também. No marketing digital, todas as plataformas do Google Ads, Facebook, Instagram Ads, todos aqueles anúncios que a gente vê, eles tentam encontrar o melhor público-alvo direcionado em função de dados e esses dados são tratados com inteligência artificial. Então anteriormente, até uns anos atrás, se vocês pararem de pensar e virem na televisão, a gente tinha anúncios que eram feitos para todas as pessoas, as empresas tinham que anunciar lá e não necessariamente a mensagem que ela queria passar faria sentido para todo mundo. Hoje em dia as empresas estão se utilizando dos algoritmos inteligentes de Google e Facebook para conseguir passar a sua mensagem para quem potencialmente tem interesse naquele produto.

**[05:17]** Como eu comentei anteriormente, o Uber, a parte de definição de caminho ou melhor, rota. Outros aplicativos de transporte coletivo se utilizam dessas técnicas. Algoritmos de tradução, todos os algoritmos que a gente usa hoje do Google Tradutor para conseguir fazer tradução simultânea ou colocar o nosso texto e a gente ter uma tradução quase perfeita de um idioma para o outro. Utiliza técnicas de inteligência artificial. Chatbots que a gente interage o tempo inteiro, eles são meio chatos ainda, tenho consciência, mas eles são projetos que estão iniciando e começam com inteligência artificial. Então assim, existem infinitas aplicações e à medida que vocês forem aprendendo essas técnicas, vocês vão perceber que no dia a dia de vocês vão ser capazes de utilizar essas técnicas para desenvolver melhorias nas suas empresas ou na vida pessoal.

**[06:02]** Então é isso, essa é uma visão geral sobre o que é inteligência artificial, do que ela é capaz e desse curso aqui. Então até a próxima aula.

---

[Como tirar suas dúvidas?](../m01-fundamentos-de-machine-learning/da20-m01-a02-como-tirar-suas-duvidas.md) →
