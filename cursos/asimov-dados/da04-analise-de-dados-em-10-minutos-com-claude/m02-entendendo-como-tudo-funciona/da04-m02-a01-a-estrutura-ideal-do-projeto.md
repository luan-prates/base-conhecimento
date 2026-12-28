---
tipo: aula
curso: "Analista de Dados"
disciplina: "Análise de dados em 10 minutos com Claude Code"
modulo: "Entendendo como tudo funciona"
aula: 1
titulo: "A estrutura ideal do projeto"
duracao: "05:22"
status: transcrita
conteudo_id: 75928
video_id: "a6787945-ed3e-4b2c-bd68-6fed3952a4fb"
temas: []
---

# A estrutura ideal do projeto

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de dados em 10 minutos com Claude Code](../da04-analise-de-dados-em-10-minutos-com-claude.md) › [Entendendo como tudo funciona](da04-m02-entendendo-como-tudo-funciona.md)

← [Como um sênior analisa dados?](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a03-como-um-senior-analisa-dados.md) · [A importância do arquivo CLAUDE.md](../m02-entendendo-como-tudo-funciona/da04-m02-a02-a-importancia-do-arquivo-claude-md.md) →

Material: <https://drive.google.com/file/d/1YAxiCA97EGnPjOj1Snh2x2CmtZBDex7a/view?usp=sharing>

## Transcrição

**[00:00]** Bom galera, então rapidamente aqui eu quero passar para vocês como que esse projeto aqui está estruturado e vocês vão receber essa mesma estrutura de pastas nos materiais de aula para que vocês possam usar nos projetos de dados de vocês. Então, a estrutura básica de arquivos é essa daqui. Tem algumas coisas a mais aqui porque eu já rodei a análise, então tem aqui o notebook da análise. Para quem não conhece, ele fica com essa extensão IPYNB, IPython Notebook. Mas primeiro eu quero passar pelas pastas com vocês. Em primeiro lugar, a pasta de dados. Aqui dentro vocês vão colocar os dados que vocês querem analisar. Então, aqui eu já vou deixar esse arquivo de vendas como um template padrão para vocês utilizar e explorar, mas vocês idealmente poderiam botar qualquer dado que vocês quiserem aqui, CSV, Excel, algum banco de dados. E se os dados não estiverem locais aqui assim, nessa mesma estrutura de projeto eu consegui fazer o cloud baixar dados de algum lugar e salvar dentro dessa pasta também.

**[00:49]** Então, caso os dados de vocês venham de alguma API e vocês não tenham isso estruturado ainda, vocês podem utilizar o próprio cloud para fazer essa integração. Saindo da pasta de dados, tem essa pasta de estilos. E aqui dentro a gente tem dois arquivos markdown, que são arquivos MD. Arquivo markdown, galera, é um arquivo de texto. Então, vocês conseguem abrir com qualquer editor de texto. Pode ser dentro do VS Code, pode ser o bloco de notas padrão... Eu aqui tenho um editor de texto qualquer, e se eu der um pouco de zoom aqui no que tem, vocês vão ver que é basicamente linhas de texto. Tem uma pequena formatação aqui que o markdown permite, que você pode botar asteriscos para representar negrito, coisas assim... Mas é um pouco de firula. Na prática, é um arquivo de texto. Eu vou fechar essa janela aqui, porque eu tenho outro programinha no meu computador, que permite ver o markdown um pouquinho mais estruturado. Então, aqui ele fica como um documento de fato, apesar de continuar sendo um arquivo markdown.

**[01:36]** Então, esse arquivo readme está basicamente explicando o que se trata dessa pasta de estilos. No caso, ele está explicando tanto para a gente quanto para o próprio cloud, quando ele for acessar essa pasta. Então, essa é a pasta opcional para incluir identidade visual dos gráficos no projeto. A gente coloca aqui imagem de referência, pode ser imagem de dashboard, paletas de cores, gráficos cujo estilo a gente curta, pode ser um jpeg, png, print, o que for... E quando a gente for rodar a análise, o cloud vai olhar essas imagens e vai atualizar o nosso design system. Então, as cores, os princípios que devem ser utilizados para plotar os gráficos, os estilos... E cada vez que o cloud for criar um gráfico, ele vai utilizar esse arquivo de design system para escolher cores, tipos de gráficos, formatação... E se a gente não colocar nada aqui na pasta de referências, que ela vem vazia, então, o design system já tem aqui um mínimo padrão, ele tem aqui as cores azul, cinza e laranja, se vocês forem olhar no nosso notebook, foi exatamente essas cores que foram utilizadas.

**[02:34]** Mas caso vocês tenham outras preferências, é só entrar na pasta de referência, colocar prints das referências que vocês têm, e aí o cloud vai utilizar e vai adaptar isso. Claro, vocês poderiam também vir no arquivo de design system em MD e alterar aqui os valores diretamente, as paletas, botar alguns princípios a mais, mas é mais fácil é só largar os prints lá e deixar o cloud se virar para depois escrever aqui dentro do design system. Beleza, saindo da pasta de estilos, entrando na pasta de scripts. Então, aqui são dois códigos de Python pequenos. Vou dar um pouco de zoom aqui só para vocês enxergarem. É código Python, não vem ao caso tanto o código específico, mas é importante saber por que eles existem. Esse código serve para subir o ambiente. Então, ele vai criar o servidor de Jupyter, onde o notebook vai estar rodando, ele vai garantir que vai usar o ambiente que o cloud instalou com o V para rodar isso, para não dar nenhum conflito de dependência, tentar usar a versão de Python errada, essas coisas que às vezes são meio chatinhas de resolver, e vai disponibilizar o link para o cloud conseguir se conectar com o Jupyter, de forma que a conexão com o MCP, que a gente já vai ver daqui a pouquinho também, funcione da melhor forma possível.

**[03:39]** E por que isso aqui é um script de Python especificamente? Porque essas coisas de setup são meio chatinhas. Se a gente não tiver uma forma específica de ligar e desligar toda vez, pode ser que funcione 90% das vezes, 10% das vezes não funcione, e aí o cloud fica lá perdido tentando ligar, religar, e a gente perde tempo nisso. Então, para essas coisas que vão ser sempre da mesma forma, sempre vai ocorrer com os mesmos passos e precisam funcionar de forma consistente, a gente criou alguns scripts aqui para fazer toda essa parte. E aqui tem um segundo script, um pouquinho menor, mas que basicamente vai fechar o servidor do Jupyter no momento que a gente fechar o cloud. Então, não vai ficar um servidor rodando no background do computador de vocês indefinidamente. Eu estou falando servidor, servidor, servidor, tá gente? Mas para quem não entende, é porque os notebooks de Jupyter, esse arquivo aqui assim, ele precisa ser aberto dentro de um servidor do Jupyter para que a gente consiga visualizar dessa forma aqui.

**[04:28]** Se vocês olharem aqui na URL, está localhost, então tem um servidor rodando dentro do meu próprio computador, mas não é um servidor externo, nada assim. É só um programinha rodando no meu computador para que eu consiga abrir os notebooks. E por fim, aqui na pasta raiz do projeto, na pasta principal, tem um arquivo de readme.md também. Se a gente for aqui abrir ele, a gente vai ver que basicamente está explicando para a gente como a gente utiliza esse projeto. Então, se vocês tiverem qualquer dúvida na hora de fazer o setup, vocês podem olhar para as instruções aqui, entender como que precisa fazer para instalar aqui os programas. De novo, toda a estrutura do projeto que eu estou passando aqui com vocês está mais escrito aqui em detalhes nesse arquivo, o que cada das coisas fazem. Basicamente, tudo que eu estou falando aqui assim, está dentro desse arquivo. E claro, não precisa necessariamente vocês lerem isso, vocês podem passar para o cloud ou para outro IA.

**[05:15]** E na próxima aula, eu quero falar especificamente desse outro arquivo aqui, CloudMD, que é muito importante para esse projeto. Então, até lá!

---

← [Como um sênior analisa dados?](../m01-a-analise-de-dados-mais-rapida-do-mundo/da04-m01-a03-como-um-senior-analisa-dados.md) · [A importância do arquivo CLAUDE.md](../m02-entendendo-como-tudo-funciona/da04-m02-a02-a-importancia-do-arquivo-claude-md.md) →
