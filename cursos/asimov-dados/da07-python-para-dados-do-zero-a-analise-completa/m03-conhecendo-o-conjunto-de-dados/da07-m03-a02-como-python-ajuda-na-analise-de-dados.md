---
tipo: aula
curso: "Analista de Dados"
disciplina: "Python para dados: do zero à análise completa"
modulo: "Conhecendo o conjunto de dados"
aula: 2
titulo: "Como Python ajuda na análise de dados"
duracao: "06:02"
status: transcrita
conteudo_id: 59240
video_id: "d55f3f09-e9a1-4964-98c4-043271aaf772"
temas: []
---

# Como Python ajuda na análise de dados

[Analista de Dados](../../00-analista-de-dados.md) › [Python para dados: do zero à análise completa](../da07-python-para-dados-do-zero-a-analise-completa.md) › [Conhecendo o conjunto de dados](da07-m03-conhecendo-o-conjunto-de-dados.md)

← [Os dados do Portal da Transparência](../m03-conhecendo-o-conjunto-de-dados/da07-m03-a01-os-dados-do-portal-da-transparencia.md) · [Conhecendo os Notebooks do Google Colab](../m03-conhecendo-o-conjunto-de-dados/da07-m03-a03-conhecendo-os-notebooks-do-google-colab.md) →

Material: <https://drive.google.com/file/d/1luIw2jYhDM8JYbgtliRk2HnwMIFDceUr/view?usp=sharing>

## Transcrição

**[00:00]** Então, galera, a gente vai agora acessar os dados que a gente acabou de baixar e entender um pouquinho como eles funcionam. Então, se eu vier aqui na minha pasta de download, deve aparecer então esse arquivo que a gente acabou de baixar e esse download é feito no formato de uma pasta compactada. Então, eu tenho que clicar aqui com o botão direito e clicar em extrair tudo, vou extrair para essa mesma pasta mesmo. Ele vai remover e extrair todos os dados que estão ali dentro. E agora vejam que na pasta de downloads de vocês vai ter a pasta compactada e também uma pasta normal de arquivos e aqui dentro tem uns dados que a gente acabou de baixar. Então, dando um pequeno zoom aqui para a gente ver melhor, vocês vão ver que esses dados são compostos por quatro planilhas. A gente tem o arquivo de viagem, trecho, pagamento e passagem. São informações diferentes relacionadas com as viagens dos servidores públicos.

**[00:47]** E se a gente der um duplo clique, vai abrir aqui com o programa de planilhas. Eu, no caso, só tenho o LibreOffice instalado aqui, mas provavelmente vai abrir com o Excel para vocês. Vai perguntar aqui algumas coisas de importação, eu vou só dar um ok aqui e aí os dados vão começar a ser carregados. E aí notem que já está levando um tempinho, é uma das vantagens de Python é que os dados são carregados mais rapidamente. Está levando um tempinho para abrir o arquivo, né? Beleza, terminou de carregar. Notem aqui a tabela, então ela tem aqui várias colunas, identificador do processo de viagem, número de proposta, situação se a viagem foi ou não foi realizada, se a viagem era urgente ou não, se a viagem é urgente tem um campo aqui para justificar porque a viagem era urgente. Se a gente vier mais para a direita aqui tem outros códigos, nome do órgão superior, nome do servidor, cargo do servidor, função, descrição, enfim...

**[01:37]** Vocês vão ver que tem bastante dados aqui. Veja que até é difícil um pouquinho a gente navegar pelos dados, porque tem algumas colunas que estão bastante compridas, e tem realmente bastante dados e bastante coisa diferente. Se a gente selecionar aqui do lado, por exemplo, para descer, veja, está até dando uma travada aqui no meu computador para vocês verem que tem essas dificuldades quando a gente trabalha com Excel ou programa de planilhas. Mas agora eu estou conseguindo aqui descer um pouco, vocês vejam a quantidade enorme de dados que tem... Se eu não me engano, tem um pouco mais de 82 mil linhas. Essa é a quantidade de dados que a gente está falando aqui nesse caso. É até um pouco difícil de a gente escrever e navegar pelas colunas com essa quantidade de dados. Se eu quisesse fazer alguma totalização por coluna, eu teria que ir lá embaixo e ver qual coluna eu estou operando, ver se está certinho, talvez demore um pouco no computador de vocês...

**[02:26]** E beleza, eu sei que Excel, esses programas têm vários botões aqui em cima, a gente consegue congelar os campos, a gente consegue fazer novas abas, consegue fazer um monte de coisa. Mas a graça de usar Python é que tudo fica mais rápido. Em parte, porque o Python vai conseguir carregar esses dados com mais velocidade, mas também porque todos esses processos manuais, digamos assim, de ter que vir aqui em cima, seleciona uma coluna, arrasta, bota uma fórmula, cria uma nova aba, aperta um botão... Esse tipo de coisa vai ficar tudo dentro de um script de Python. E às vezes, coisas que a gente precisa fazer, sei lá, 10 cliques no Excel em Python, é uma linha de comando, a gente roda e já vê o resultado instantaneamente. É um pouco difícil de explicar quando a gente nunca teve esse contato, mas eu espero que aqui no curso vocês percebam isso... E quando vocês começarem a trabalhar de fato com Python, eu acredito que vocês vão ter muita dificuldade de voltar para o Excel, porque vai ficar parecendo uma coisa muito lenta, muito demorada, e a gente tem que ficar fazendo muitos cliques para fazer coisa que em Python é muito rápida.

**[03:24]** E só para explicar para vocês, esses dados aqui estão no formato CSV. Esse formato, para quem não sabe, é como se fosse uma tabela que está escrita dentro de um arquivo de texto, que a gente pode abrir com um bloco de notas normal mesmo. Vou mostrar aqui para vocês. Então, vou fechar essa planilha... E aqui eu vou abrir essa planilha clicando com o botão direito, indo em abrir com o bloco de notas... Vejam que está demorando um pouquinho para carregar também... E agora ele terminou. E vejam que aqui assim são, na verdade, várias linhas que representam cada uma das linhas da tabela. E as colunas da tabela são delimitadas geralmente por um caractere especial. É muito comum a gente ver vírgula como sendo esse caractere, mas no caso é que assim como vírgula tem um significado especial em português, o caractere utilizado é ponto e vírgula. Então, vejam aqui assim, tem um ponto e vírgula...

**[04:12]** Então, essa parte aqui na esquerda seria a primeira coluna... Aí depois, essa parte aqui seria o primeiro valor na próxima linha, que seria da primeira coluna... Aí tem ponto e vírgula aqui... Aí vem o valor da segunda coluna, terceira coluna e assim por diante. A maior parte dos programas de planilha sabem lidar relativamente bem com arquivos CSV, mas sempre existe a chance de tentar abrir o arquivo e dar algum problema ou de interpretar algum caractere de forma diferente... E aí a gente tem aquelas situações onde todo o arquivo fica colado em uma coluna e a gente não entende muito bem porquê. E aqui Python também é uma ferramenta ótima para se utilizar, porque a gente consegue ter um controle muito fino do processo de importação de dados. Existem módulos em Python que permite a gente ler arquivos CSV fazendo esses ajustes finos e logo mais a gente vai falar sobre eles...

**[05:00]** Mas mesmo em último caso, se eu precisasse ler o arquivo linha por linha como texto mesmo, eu poderia fazer isso em Python e conseguiria ainda estabelecer uma lógica qualquer para conseguir ler os dados. Isso obviamente dá mais trabalho, mas é o tipo de flexibilidade que Excel e outros programas parecidos simplesmente não têm. E além disso, Python já é tão utilizado para análise de dados que praticamente qualquer tipo de arquivo pode ser importado e trabalhado dentro de Python. Então, além de planilhas e arquivos de texto, poderia trabalhar com PDFs, com arquivos de áudio e vídeo, poderia trabalhar com dados que vêm de alguma API, tudo isso usando a mesma linguagem. E a melhor parte disso é que a comunidade de Python é tão grande que alguém certamente já criou um código em Python para trabalhar com todos os tipos de arquivo que a gente pode encontrar por aí.

**[05:45]** Então, muitas vezes a gente consegue pegar esse código pronto na forma de bibliotecas dentro do Python e simplesmente importar esse código e já sair usando sem precisar escrever ele nós mesmos. E é essa combinação de praticidade com uma comunidade grande que faz Python ser tão poderoso para análise de dados.

---

← [Os dados do Portal da Transparência](../m03-conhecendo-o-conjunto-de-dados/da07-m03-a01-os-dados-do-portal-da-transparencia.md) · [Conhecendo os Notebooks do Google Colab](../m03-conhecendo-o-conjunto-de-dados/da07-m03-a03-conhecendo-os-notebooks-do-google-colab.md) →
