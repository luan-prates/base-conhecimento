---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Construindo nosso site"
aula: 3
titulo: "Primeira página: página inicial do site"
duracao: "08:43"
status: transcrita
conteudo_id: 77983
video_id: "89e4b790-2702-4254-9f62-cb66592511e8"
temas: []
---

# Primeira página: página inicial do site

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Construindo nosso site](ad04-m02-construindo-nosso-site.md)

← [Um cabeçalho e rodapé únicos pra todas as páginas](../m02-construindo-nosso-site/ad04-m02-a02-um-cabecalho-e-rodape-unicos-pra-todas-as-paginas.md) · [Segunda página: página de catalogo](../m02-construindo-nosso-site/ad04-m02-a04-segunda-pagina-pagina-de-catalogo.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Agora que a gente tem uma estrutura compartilhada do rodapé e do cabeçalho, chegou a hora da gente construir a nossa primeira página, a página inicial. E essa página é muito importante, porque ela vai ser a primeira página que a pessoa vai acessar ao abrir teu site. A primeira dobra é aquela que aparece quando a pessoa abre o site. Precisa deixar a proposta bem clara, tem que ter um título, um subtítulo, tem que passar a ideia principal do teu site. Então agora a gente vai começar a editar de fato a nossa página inicial. Aqui a gente pode ver que tem botões, esses botões aqui eles também estão colocados de forma forçada no nosso código. Vamos transformar eles agora para componente, porque a gente vai precisar reutilizar eles em outras páginas. O prompt vai ser o mesmo, mas ao invés de pedir para adaptar o rodapé, eu vou pedir para adaptar os botões do site. Então adapte os nossos botões para a componente.

**[00:46]** Mas eu não vou pedir para inserir no layout, porque os botões não vão estar sempre na mesma posição. Eles vão variar de acordo com a página. Então aqui como a gente pode ver, ele já criou o nosso botão .astro e ele vai verificar aonde que o botão estava sendo inserido de forma forçada no nosso HTML e já vai trocar para utilizar o componente. Já trocou na nossa página inicial, que antes era de forma forçada, agora a gente está utilizando já o nosso novo componente botão. E agora vem outra magia do astro. Com o botão transformado em componente, se eu quiser modificar ele, eu só preciso modificar ele uma vez e ele vai ser adaptado automaticamente em todas as páginas que aquele botão aparece. E agora eu quero modificar o visual desse botão. Eu não quero mais ele redondo, eu quero ele quadrado. Então eu vou pedir. Diminua as bordas arredondadas dos botões.

**[01:34]** Eu quero que eles sejam levemente arredondados. E aqui percebe que a Inteligência Artificial nem está tentando ler o arquivo index, que era o nosso HTML puro antigamente. Ele foi direto no nosso componente botão. Porque ele sabe que se mudar no componente, automaticamente vai replicar em todas as outras páginas. E pronto, a gente já tem o nosso novo visual do botão. Mas eu quero um pouquinho menos arredondado. Então eu vou pedir. Deixe um pouco menos arredondado. Pronto, ele mudou lá de novo no botão. E agora sim está como eu quero. Outra coisa que eu quero mudar nesse botão são as sombras. Esse botão aqui eu estou achando ele com muita sombra. E eu quero trazer um aspecto mais clean para esse site. Então eu vou pedir para remover as sombras.

**[02:20]** Remova as sombras do botão. E pronto, ele já removeu aqui as sombras. Na minha opinião, eu achei melhor do que com sombra. Então vai ficar assim. Esse é o novo visual do botão. Agora a gente pode fazer os ajustes em outras dobras que a gente deseja. Essa segunda eu acho que se encaixa perfeitamente nesse site. Então eu vou deixar ela como ela está. Essa terceira dobra a gente percebe que tem alguns cards. E a gente pode querer reutilizar eles depois. Então já vamos transformar eles também em componentes. Eu só vou copiar o trecho onde tem essa frase. E eu vou mandar aqui para IA. Na dobra que temos essa frase, temos também alguns cards. Transforme-os em componentes. Pronto, ele já foi lá. Ele já criou mais um componente para a gente.

**[03:05]** Então se a gente quiser reutilizar em outras páginas, a gente já pode. E também já removeu aquele código forçado da nossa página inicial. E dá para perceber também que o nosso código da página inicial vai diminuindo cada vez mais conforme a gente vai adaptando para componentes. E isso ajuda muito na hora da manutenção utilizando a inteligência artificial. Porque ela vai diretamente nos pontos críticos que ela precisa mudar. E aqui a gente já chegou na nossa última dobra. E aqui eu quero mudar completamente. Antes de deletar essa dobra que eu não quero mais, eu vou criar novas dobras. Justamente para mostrar para vocês como que funciona essa parte de criação de dobras em uma página. Então eu vou pedir para ela o que eu estou imaginando. Ao invés de a gente ter essa única dobra aqui, eu vou dividir ela em três dobras. Duas dobras dessas vão ser completamente novas. Uma eu quero que apareça frases rolando na horizontal de forma automática.

**[03:54]** Abaixo disso eu quero que esse vídeo de fundo esteja rodando só que com uma altura menor. E por fim eu quero mostrar as especificações técnicas dessa caneta. Então eu vou pedir para ela começar a criar essas três novas dobras. Crie para mim uma nova dobra na página inicial. Essa dobra deve ter um marquim infinito. Marquim infinito é justamente um termo mais técnico desse componente que fica se arrastando na horizontal. Com palavras que remetam a essa caneta. Use uma fonte cursiva e o fundo dessa dobra deve ser 100% preto. E aqui uma coisa interessante que ele criou foi o componente do marquim. Que eu nem pedi para ele, mas ele acabou criando.

**[04:39]** E isso é muito útil porque depois se eu quiser reaproveitar em outra página, eu posso. É só mudar as palavras. Então aqui vamos ver como é que ele ficou. Já ficou bem legal, mas eu estou achando muito rápido e muito alto. Então o que eu vou pedir? Vou pedir em tópicos. 1. Diminua a altura dessa nova dobra. 2. Quero apenas uma linha de marquim. 3. Diminua a velocidade. E 4. Eu quero outra fonte. Uma mais luxuosa. Agora vamos ver como ficou o resultado. Era exatamente isso que eu estava imaginando. Mas o que eu quero? Dá para perceber que tem algumas letras que estão sendo cortadas.

**[05:25]** Então vou pedir só para ela ajustar isso aí. Tem algumas letras que estão sendo cortadas. Beleza, é exatamente isso. Mas essa dobra ainda ficou muito alta. Então vou pedir novamente. Diminua ainda mais essa dobra. Diminua as margens e paddings dela. Paddings é justamente essa margem interior que tem dentro daquela dobra. Beleza, agora vamos ver o resultado. Era exatamente isso que eu estava querendo. E agora vamos fazer a dobra que vem abaixo disso aqui. Eu quero rodar esse vídeo que está aqui atrás. Só que eu não quero que ocupe todo o espaço de tela. Eu quero que seja menor isso aqui. E eu também não quero esse fundo mais escuro que está tapando um pouco a imagem. Então vamos pedir.

**[06:10]** Crie outra dobra que deve ir abaixo do marquim. Essa nova dobra deve utilizar o mesmo vídeo da última dobra. Porém eu quero uma altura 50% maior que a altura da dobra do marquim. Não utilize overlay no vídeo. Overlay é justamente essa parte que deixa o vídeo mais escuro. Perfeito, era exatamente isso que eu estava imaginando. Eu só vou pedir para ser 70% maior. Eu acho que vai ser melhor. Deixa 70% maior. Tá, perfeito. Era exatamente isso que eu estava imaginando. A única coisa agora que eu quero é trocar completamente essa última dobra aqui. Mas antes de apagar ela, vamos fazer a última dobra que vem abaixo desse vídeo aqui. Crie agora mais uma dobra com uma tabela de especificações técnicas da caneta.

**[07:01]** Desejo o fundo completamente preto. Tá, ele já fez. Vamos ver como é que ficou o resultado. Não era isso aqui que eu estava querendo. Então eu vou procurar uma imagem com uma referência de como que eu quero mais ou menos que ele faça. Eu achei esse site aqui que tem mais ou menos o que eu estou imaginando. Então eu vou tirar um print desse trecho aqui. E eu vou jogar aqui para a inteligência artificial ver a minha referência. Quero assim, porém alinhado para a esquerda e sem bordas arredondadas. Beleza, ele já chegou aonde eu quero. Mas eu quero descrições mais curtas. Eu quero uma ficha técnica mais curta, sem tanta palavra, sem tanta frase. Desejo uma ficha técnica mais simples. Apenas característica e um número. No máximo um número mais palavra.

**[07:47]** Beleza, ele já terminou de fazer os ajustes. E era exatamente isso aqui que eu estava imaginando. Mas percebe que ele misturou aqui a fonte de cima e a fonte de baixo. Eu quero que ele mantenha tudo sempre a mesma fonte. Mantenha sempre a mesma fonte das outras dobras. Perfeito, ele já modificou e ficou exatamente aqui como eu quero. Agora só falta deletar essa última dobra que a gente não vai mais utilizar. Delete a última dobra. Não é mais necessário. Pronto, agora a gente já tem a nossa página inicial finalizada. A gente já transformou grande parte dela em componentes. Então a gente pode reutilizar nas outras páginas. Como por exemplo os botões, esses cards aqui, o marquinho infinito, a parte do vídeo. Tudo isso já virou componente e a gente pode reutilizar nas outras páginas.

**[08:32]** Com isso a gente já pode ir para nossa segunda etapa. Na próxima aula a gente vai construir a nossa segunda página do projeto. E a gente vai reutilizar os componentes que a gente já criou antes para acelerar ainda mais o nosso processo.

---

← [Um cabeçalho e rodapé únicos pra todas as páginas](../m02-construindo-nosso-site/ad04-m02-a02-um-cabecalho-e-rodape-unicos-pra-todas-as-paginas.md) · [Segunda página: página de catalogo](../m02-construindo-nosso-site/ad04-m02-a04-segunda-pagina-pagina-de-catalogo.md) →
