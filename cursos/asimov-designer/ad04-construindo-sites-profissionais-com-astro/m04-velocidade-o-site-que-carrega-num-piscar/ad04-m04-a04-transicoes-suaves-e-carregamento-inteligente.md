---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Velocidade: o site que carrega num piscar"
aula: 4
titulo: "Transições suaves e carregamento inteligente"
duracao: "03:45"
status: transcrita
conteudo_id: 77999
video_id: "9081a10a-1eb5-44a5-8e5f-5b2d6ef501d4"
temas: []
---

# Transições suaves e carregamento inteligente

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Velocidade: o site que carrega num piscar](ad04-m04-velocidade-o-site-que-carrega-num-piscar.md)

← [Imagens e videos leves sem perder qualidade](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a03-imagens-e-videos-leves-sem-perder-qualidade.md) · [Rumo à nota verde: a rodada final de otimização](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a05-rumo-a-nota-verde-a-rodada-final-de-otimizacao.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Agora o nosso site já está mais leve e chegou a hora de falar daquele toque que faz o nosso site parecer ainda mais bem acabado, o movimento. E a animação boa não é só aquela que chama a atenção, mas sim aquela animação que é rápida, é fluida e não estraga a experiência do usuário. Nessa aula a gente vai trabalhar com transições inteligentes entre as páginas. O objetivo é deixar o site ainda mais fluido e evitar que ele recarregue coisas que já foram carregadas antes. Com os próprios recursos do Astro, agora a navegação pode ganhar transições sem deixar o site pesado. A gente consegue preservar alguns componentes entre as páginas e evitar com que elas fiquem recarregando o tempo inteiro. Então vou mostrar pra vocês agora como que a gente pode começar a fazer isso. Então a primeira coisa que a gente vai utilizar aqui vai ser um atributo chamado transition persist.

**[00:46]** Isso vai evitar com que elementos que se repitam em todas as páginas fiquem recarregando continuamente. Então aqui no prompt eu estou instruindo a inteligência artificial para colocar o transition persist em elementos que não devem piscar toda hora que troque de página. Como por exemplo o nosso cabeçalho rodapé. Perfeito, o IA já terminou. E aqui a gente já consegue perceber que o nosso cabeçalho, quando a gente navega entre as páginas, ele não precisa ficar recarregando. Ele já carregou uma vez e o site está mais fluido. E o mesmo está acontecendo com o nosso rodapé. Claro que a gente não está conseguindo ver aqui, porque ele fica lá embaixo. Mas isso aqui, mesmo que a gente não esteja vendo, ele está deixando o site mais fluido e mais otimizado porque ele não está precisando carregar isso aqui o tempo inteiro. Outro poder que a gente ganha com o Astro é evitar que uma página recarregue completamente se ela já foi carregada antes.

**[01:33]** E para utilizar esse poder é muito simples. A gente vai utilizar uma coisa chamada Astro Client Router. No Astro, basta a gente adicionar esse componente Client Router no head do nosso layout principal. E isso vai ativar a navegação sem precisar recarregar a página inteira todo o tempo. Esse prompt também vai estar na matéria de vocês, então é só copiar e colar e automaticamente a IA já vai fazer tudo sozinha. Então é só a gente dar Enter. A IA já fez isso. E agora, conforme a gente navega nas páginas, a gente consegue ver que sim, ela está muito mais rápida. E o que já foi carregado antes, ela não precisa carregar novamente. Outro poder que eu quero entregar para vocês é uma dica de um site, onde vocês podem encontrar animações de texto, componentes e coisas que vocês podem reutilizar no site de vocês de forma muito mais rápida e simples. O site é esse React Beats aqui.

**[02:20]** E como vocês podem ver, aqui a gente tem várias animações de texto que vocês podem só copiar o prompt e jogar para a IA de vocês. Ou, por exemplo, tem animações de botões. E aqui a gente também tem vários tipos de animações. Então aqui a gente tem um para background, onde vai desenhando um grid. A gente tem fade. A gente tem um componente com uma borda eletrônica. A gente tem esse outro efeito legal no background. A gente tem efeito até mesmo para cursor. Fora outras coisas. Aqui tu pode pegar um componente completamente pronto, que tu tenha gostado. É só copiar o prompt e pedir para a IA copiar para vocês. Mas uma dica é, não coloquem efeitos demais no site de vocês, senão vai ficar pesado e vai perder um pouco o sentido. Pode deixar o usuário final ainda mais confuso. No nosso caso, eu vou colocar apenas uma única animação aqui mesmo no texto, nos títulos.

**[03:06]** Eu vou trocar essa animação que tem de fade e eu vou puxar essa animação de text type, só para vocês verem como é fácil trocar uma animação ou colocar uma animação num site. É simplesmente só copiar o prompt e pedir. No título da segunda dobra, utilize essa animação usando apenas astro. A IA já terminou de gerar e agora se a gente voltar aqui no nosso site, a gente pode ver que ela já conseguiu implementar essa animação com sucesso. Pronto, a gente já ativou vários recursos para otimizar cada vez mais o nosso site. E agora na próxima aula, a gente vai rodar uma segunda vez lá no Pagespeed Insights para ver quais são as nossas novas notas.

---

← [Imagens e videos leves sem perder qualidade](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a03-imagens-e-videos-leves-sem-perder-qualidade.md) · [Rumo à nota verde: a rodada final de otimização](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a05-rumo-a-nota-verde-a-rodada-final-de-otimizacao.md) →
