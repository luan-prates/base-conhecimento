---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gerando Relatórios PDF via Excel (projeto)"
modulo: "Gerando e estilizando o relatório PDF"
aula: 2
titulo: "Adicionando o layout ao PDF"
duracao: "06:33"
status: transcrita
conteudo_id: 1141
video_id: "90de6fab-ca42-4734-8f5d-5045842147c1"
temas: []
---

# Adicionando o layout ao PDF

[Analista de Dados](../../00-analista-de-dados.md) › [Gerando Relatórios PDF via Excel (projeto)](../da37-gerando-relatorios-pdf-via-excel-projeto.md) › [Gerando e estilizando o relatório PDF](da37-m03-gerando-e-estilizando-o-relatorio-pdf.md)

← [Transformando HTML em PDF](../m03-gerando-e-estilizando-o-relatorio-pdf/da37-m03-a01-transformando-html-em-pdf.md) · [Estruturação final do projeto](../m03-gerando-e-estilizando-o-relatorio-pdf/da37-m03-a03-estruturacao-final-do-projeto.md) →

Material: <https://drive.google.com/file/d/1LpFdzK5YK8xBx5eOMD5UME_xHGWMXCmj/view?usp=sharing>

## Transcrição

**[00:00]** Fala, galera! A gente tá quase lá, quase terminando esse projeto. Falta só a parte da gente adicionar o layout, algum tipo de modelo que a gente queira que o nosso relatório tenha para não ficar com o fundo completamente branco, sem muita edição. Então, só para dar uma ideia para vocês, lá na nossa pasta de assets, os outros dois arquivos que a gente tem são do layout do relatório. Então, um deles é o arquivo PDF, que é o que a gente vai utilizar para colar em cima, então é simplesmente um arquivo que tem algumas formas geométricas, tem um espaço que poderia ser preenchido pelo logo da empresa, mas vocês podem pensar em utilizar isso ou criar o arquivo da forma que vocês quiserem. Eu não sou nenhum designer, então de repente, se vocês não tiverem muita noção de como trabalhar com esse tipo de coisa, o ideal seria mesmo contratar um designer ou pedir para alguém da empresa, se for o caso, mas se vocês quiserem se aventurar, vocês podem gerar um arquivo PDF a partir de algum outro programa.

**[00:50]** E só para dar uma ideia para vocês, existe um programa chamado Inkscape, que pode ser usado para trabalhar com gráficos de vetores, coisas do tipo, e pode ser utilizado para gerar arquivos PDF, como esse layout que eu gerei. Então, para fazer isso, só para mostrar para vocês e vocês entenderem de onde veio isso, é um programa com essa cara aqui, onde eu posso pegar, criar elementos, arrastar... Posso pegar e mudar a cor, então vocês poderiam pegar e fazer o layout da forma que vocês acham que faz sentido. Dá para pegar esse elemento aqui e transformar ele em um outro formato. Enfim, quem é designer já deve estar achando ruim ouvir falar disso, porque provavelmente existem ferramentas muito melhores para esse tipo de coisa, mas para quebrar o galho, para fazer alguma coisa relativamente simples, é uma alternativa que vocês poderiam utilizar e depois exportar esse arquivo aqui como um arquivo PDF.

**[01:36]** Para daí, por exemplo, combinar, usar o layout no arquivo que a gente já gerou no resto desse projeto. Então, beleza, feito esse parênteses, vamos agora entender como é que a gente adiciona o layout, seja ele qual for, ao nosso arquivo já renderizado. Então, isso é muito simples, a gente vai usar um outro pacote que se chama PyPDF. Quem fez o curso de Lean e Manipulando Arquivos PDF já conheceu bastante a fundo esse pacote, porque ele permite diversas manipulações, mas aqui a gente vai fazer um específico, que é adicionar uma marca d'água, adicionar um carimbo, que efetivamente vai colocar um arquivo PDF sobre o outro. Então, para isso, eu preciso só do arquivo do layout, que no caso é layout-relatório, acho que esse é o nome que eu botei, vou até confirmar, .pdf. E o caminho para o layout, que seria então a variável que vem aqui do config desse dicionário, a pasta assets.

**[02:29]** Então, config, pasta assets, e aí barra arquivo layout, layout, assim. Então, para pegar o arquivo do layout em si, o que a gente pode fazer é pegar o pypdf.pdfreader, então é um leitor de PDF, e ele aceita o caminho, então vou passar o caminho do layout, e eu já vou acessar o atributo dele pages, que são todas as páginas, no caso é um pdf com uma página única, que é a página que a gente quer pegar do layout, e eu vou acessar isso, então, como 0, porque a primeira página é a única página que tem nesse pdf, e aí eu já vou chamar isso de layout-pdf. Beleza, e aí fora isso, o que eu tenho que fazer é carregar o pdf que eu já tenho, que eu já escrevi aqui, logo nessa linha de cima.

**[03:20]** Então, o que eu vou fazer aqui é pdf igual a pypdf.pdfwriter, dessa forma aqui, e aí esse pdf writer já aceita o argumento que chama cloneFrom, para ele saber que ele vai clonar esse arquivo que eu vou começar a escrever coisas dentro, a partir de um outro arquivo que já existe. E esse caminho aqui vai ser o próprio caminho do relatório que eu já montei aqui anteriormente, então vou botar agora caminho-relatório. E agora, a única coisa que falta fazer é pegar o pdf.pages0, ou seja, a primeira página do relatório que eu já gerei, e aí eu vou chamar a função mergePage, ou seja, eu vou combinar essa página com quem? Com o layout. Então, efetivamente, eu vou colar uma coisa por cima da outra, então eu vou botar layout-pdf, e eu vou botar ainda over igual a true.

**[04:10]** Isso daqui, no caso, não vai ter muito problema, porque o layout e as tabelas não estão se encostando, mas basicamente o que isso significa é que se o layout ficar superposto com alguma das partes que tem no outro pdf, então o layout vai ficar por cima. Se eu passasse false, então o layout ficaria por baixo e a tabela, por exemplo, ficaria por cima. Tendo feito, então, essa combinação aqui, o que eu preciso fazer só é pdf.write para escrever isso de volta em algum arquivo, e no caso, o que eu vou fazer, eu já vou usar o próprio caminho do relatório aqui. O que significa isso? Significa que nesse código aqui eu primeiro gerei o pdf sem ter o layout junto com ele, mas nesse código aqui embaixo, eu estou sobrescrevendo aquele mesmo pdf já gerado usando o mesmo caminho, ou seja, no final, efetivamente, quando executar todo o código, vai aparecer só um pdf final, que vai ser o pdf já com layout.

**[05:02]** Então agora, executando aqui, eu errei alguma das chamadas aqui, pypdf, executando, deu um retorno aqui, mas não importa muito para a gente, ele executou sem nenhum problema, e se a gente for olhar agora o arquivo output, relatório mensal do mês 1, a gente vai ver que então ele apareceu agora com a formatação. Então, deu tudo certo, ele efetivamente combinou o relatório que a gente tinha antes com esse template, com esse layout que eu coloquei e inseri como se fosse um carimbo. Se a gente for olhar aqui o relatório do mês de março, eu acredito que ele ainda está gerado da forma antiga, mas para a gente ver ele atualizar então, eu vou voltar aqui para cima do código, trocar aqui para 3 e rodar todo esse bloco que a gente já estava rodando, deu tudo certo aqui, olhando agora o relatório de março, dá para ver que a gente conseguiu colar então por cima o layout.

**[05:52]** Então, no fundo esse projeto é isso pessoal, é que assim a gente terminou tudo o que a gente precisava fazer. Vocês podem imaginar que vocês poderiam trocar aqui o layout, vocês poderiam trocar a análise que vocês estão fazendo, vocês poderiam trocar a formatação de CSS, a fonte que está sendo utilizada, os cabeçalhos aqui assim, mexendo lá naquele template de Jinja, então as peças estão todas aí, cabe a vocês pensar o tipo de relatório que vocês querem fazer, que vocês querem entregar. A gente vai ter mais uma aula ainda, só para finalizar, para passar essa última parte aqui para dentro de um outro script, e assim a gente sai com um projeto bem formatado, em vários scripts separados, e que vai gerar o relatório final a partir de uma série de parâmetros que a gente passa no começo, então até lá.

---

← [Transformando HTML em PDF](../m03-gerando-e-estilizando-o-relatorio-pdf/da37-m03-a01-transformando-html-em-pdf.md) · [Estruturação final do projeto](../m03-gerando-e-estilizando-o-relatorio-pdf/da37-m03-a03-estruturacao-final-do-projeto.md) →
