---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 2
titulo: "DESAFIO – Modificando arquivo html"
duracao: "14:22"
status: transcrita
conteudo_id: 1225
video_id: "4dca6602-6a24-4af7-b43c-bcad8188b374"
temas: []
---

# DESAFIO – Modificando arquivo html

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [Lendo e Escrevendo Arquivos de Texto](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a01-lendo-e-escrevendo-arquivos-de-texto.md) · [Lendo e Escrevendo Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a03-lendo-e-escrevendo-planilhas.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Perfeito pessoal, então vamos para mais uma aula. Essa aula será um desafio e consistirá em manipulação de HTML. Eu não sei se vocês sabem, mas HTML são os arquivos que constituem todas as páginas web, então todo o esqueleto de uma página web vai estar constituído no arquivo HTML que faz aquela página. E este arquivo HTML não passa de um arquivo de texto, como os arquivos que a gente estava vendo. A única coisa que muda é o formato dele, .html em vez de .txt, mas basicamente ele é um arquivo de texto. Sendo um arquivo de texto, a gente já sabe ler e escrever arquivos de texto, então a gente pode manipular esses arquivos HTML, é o que a gente vai fazer aqui nessa aula. Então vamos lá, eu coloquei aqui um HTML de exemplo, é uma lista de afazeres, um todo list que eu criei há um tempo atrás.

**[00:56]** Deixa eu mostrar qual o resultado quando a gente roda este HTML no nosso browser. Então, vamos show in browser, é isso aqui. Como é que eu posso rodar? Posso abrir meu browser, ali o VS Code tem essa facilidade de a gente conseguir abrir facilmente, mas a gente pode colocar só todo o caminho até nosso HTML para abrir ele no browser, tá bom? Poderia fazer assim, vamos copiar o caminho, acredito que vai funcionar da mesma forma. Aí, então eu posso só copiar o caminho do arquivo, rodar, tá aqui. Então é uma listinha de tarefas, tem algumas tarefas, ir ao shopping, passear com o cachorro, almoçar. Tarefas bem básicas, é bom lembrar de almoçar, hein?

**[01:43]** Se a gente for ver o que se constitui este HTML, ele tem vários elementos aqui que fazem parte da estilização dele, para ele ficar bonitinho. E aqui a gente pode ver que temos uma lista, e é um item de lista dentro de HTML. Aqui tem um item de lista, aqui tem um outro item de lista, e aqui tem outro item de lista, que são os nossos afazeres, ir ao shopping, passear com o cachorro, almoçar. Então, por exemplo, se eu tiro o almoçar, vou salvar o HTML, vou dar um F5, sumiu o almoçar. Se eu colocar o almoçar de volta, com o CTRL Z aqui, salvei, F5, tá ali o almoçar de volta.

**[02:36]** O que a gente quer, então, nesse desafio? A gente quer conseguir retirar alguns itens dessa lista. Então, por exemplo, se eu quiser tirar o passear com o cachorro, eu quero retirar toda essa parte do meu HTML, simples assim, vamos ver. É exatamente isso que ele faz, já tá aqui em cima, né? Não vou mostrar muito como é que eu fiz. Mas, se eu rodo essa função removeItem, coloquei o passear com o cachorro, vou rodar, rodou, ele deu uma lista atualizada, só pra eu não copiar sobre aquela lista antiga, pra gente poder ver as duas. Vou abrir ela no browser, então a gente pode copiar todo o caminho, tá aqui meu browser, essa é a lista normal, e aqui é a lista atualizada.

**[03:25]** Sumiu o passear com o cachorro, retirei o item. Perfeito? É só isso que a gente tem que fazer, conseguir abrir aquele arquivo HTML, ler todas as linhas dele, retirar as linhas que a gente não quer, que compõem aquela lista, e depois salvar no novo arquivo atualizado. Perfeito? Então, se vocês puderem tentar exercitar um pouco o que a gente aprendeu na última aula, tentando resolver esse desafio, seria ótimo. E agora eu vou começar a resolver esse desafio. Então, pausem o vídeo aí, resolvam, e depois voltem. Perfeito, vamos começar a resolver esse desafio. from paths lib, import path clássico, qual o item que a gente vai remover?

**[04:16]** Item remover vai ser igual ao passear com o cachorro. Esse é o string de passear com o cachorro. Pasta atual, pra não ter erro, vocês já sabem. Primeira coisa, vamos abrir e ler o nosso arquivo atual. Ele está aqui dentro do desafio textos. Então aqui a gente vai dar desafio textos, barra, view, lista, ponto, html.

**[05:10]** As, html, perfeito. Primeira coisa, vamos ler essas linhas. Linhas, html, é igual, html, ponto, readlines. Isso aqui vocês já sabem. Então, agora a gente vai ter que iterar sobre esses itens de lista, a gente pode até ver antes, pra vocês saberem o que a gente tem. A gente vai ter aqui as listas, se não ficar muito bom, vamos fazer um for aqui pra... for i, vírgula, linha. Acredito que vocês já conheçam essa função enumerate.

**[05:57]** Caso você não conheça a função enumerate, o que ele faz basicamente? Ele faz uma iteração sobre todos os itens de uma lista, e ele vai retornar primeiro qual é o item, então o número desse item, item 0, item 1, item 2, e qual é o valor desse item que está dentro da lista, linha, que eu chamei de linha. Então, o 0 é essa linha aqui, o 1 é essa linha aqui, o 2 é uma linha vazia, o 3 é uma linha vazia, depois 4 html, a gente pode conferir aqui, 1, 2, linha vazia, linha vazia, html, assim por diante. Então ele vai sempre nos dar o número do item também, o que pode ser bastante útil.

**[06:48]** Já vou aproveitar esse mesmo for aqui, então a gente vai querer nova linha html. Então vou refazer as linhas, retirando as que eu não quero. Primeira coisa, if item remover, se aquele item remover está, primeira coisa na verdade, vamos voltar. Se eu vejo que o passear cachorro está presente, eu já quero retirar linhas anteriores ao passear cachorro, correto?

**[07:34]** Então se eu tiver nessa linha, e eu ver que a linha mais 2 contém passear cachorro, eu já quero remover essa linha, e vou removendo até chegar nesse elemento aqui, que é o barra li, que é o fechamento da lista. Então se eu tiver aqui, no mais 2, aparecer passear cachorro, eu já não quero mais escrever. Então como é que eu faço isso? if item remover na minha lista, i mais 2, então eu não quero mais escrever esse item. Eu vou criar uma variável que vai me guiar para quando eu devo escrever e quando eu não devo escrever.

**[08:20]** Em geral eu devo escrever as linhas, escrever linha igual ao outro, então se eu for escrever linha, eu vou adicionar a nossa lista, a linha, a nossa nova lista. Ou seja, se tem um item remover no linhas i mais 2, então eu quero parar de escrever, escrever linha vai se tornar falso. Então a gente não vai mais entrar e não vai apendar ou vai adicionar a nossa nova lista de linhas, que vai ser a lista de linhas final que a gente vai adicionar no nosso html.

**[09:10]** Perfeito? Então ficou falso. Mas ele tem que ficar falso até determinado momento. Esse aí fica falso, se não escrever, mas se ele perceber que chegou ao barra li, ele tem que voltar a escrever. Então if in linha, o escrever tem que voltar a ser true. E caso ele já estava escrevendo e ele veja uma barra linha aqui, ele vai colocar o escrever igual a true, mas o escrever já era true, então não vai fazer diferença nenhuma. Portanto, se ele cair nessa barra ali que era do ir ao shopping, ele já vai estar escrevendo, já vai estar com o escrever linha igual a true.

**[10:00]** Então ele vai entrar nesse if, mas ele vai só falar que o escreverdinho é igual a true de novo, então não vai dar diferença alguma. Perfeito gente? Só um detalhe né? Isso aqui pode gerar algum erro no nosso código, portanto eu posso rodar aqui e mostrar para vocês. Que vai gerar um erro no nosso código. Vou printar ali onde a gente está adicionando e a gente já vai debugando ao mesmo tempo. Olha aqui. Por que? Porque a gente chegou nos últimos elementos da nossa linha e tentou fazer um i mais dois, mas não teria mais aquele elemento. Digamos que eu estou no último elemento da minha lista e tento fazer um i mais dois, aquele elemento não index, não tem um index para aquele elemento e acaba gerando um erro.

**[10:53]** Porque a nossa lista não é grande o suficiente. Então o que a gente tem que fazer? Aqui a gente só vai fazer essa verificação if o i atual for menor do que o len da minha linha listas menos 3. Aqui eu vou colocar um e. Então a gente só vai fazer essa verificação do i mais dois se a gente tiver elementos bem antes, até o i menos 3. Ou seja, a gente vai fazendo o for e até chegar aqui no i menos 3 ele vai fazer. Porque quando ele tentar pegar o i mais dois ele não vai nem entrar aqui.

**[11:46]** Ele vai dar um falso aqui, então não vai nem tentar fazer essa comparação aqui. Vamos rodar de novo, vamos ver se a gente obteve erro 1. Pronto, não tivemos erro. Corrigido. Isso é um erro comum de tentar fazer a indexação de uma lista que é de um valor maior do que o comprimento total da lista. Por isso esse tipo de verificação é sempre importante quando a gente faz esse tipo de indexação. E agora para finalizar a gente só tem que escrever a nossa lista atualizada. Bem fácil. Até copiar o que a gente tem aqui em cima. Só que agora vai ser a lista atualizada. Vamos escrever a nossa lista atualizada.

**[12:32]** html.writeLines. E agora a gente vai pegar uma nova linha html. Perfeito, vamos rodar. Nova linha html, vamos ver se está lá. Sumiu o passear cachorro. Se a gente abrir isso aqui no nosso browser, está aqui. Nossa lista atualizada. E já tem o passear cachorro.

**[13:19]** E era isso pessoal, eu acho que esse desafio é interessante porque digamos que vocês trabalham com desenvolvimento web. E vocês tem todo um site com diversos arquivos html. E nesses arquivos vocês tem um cabeçalho, por exemplo, que vocês querem substituir. E querem substituir de todos os arquivos de uma vez só. Vocês podem utilizar Python para isso, para fazer esse tipo de automações, modificando esses arquivos, todos os arquivos de uma vez. Digamos que fosse 100 arquivos. Seria muito fácil, era só fazer uma interação de arquivo em arquivo. Bom, e essa é a ideia do nosso curso, facilitar a nossa vida. Ver que algumas tarefas às vezes podem ser muito laboriosas, muito difíceis e muito manuais, e a gente pode criar scripts simples, no caso aqui a gente demorou 5 a 10 minutos, e criamos um script que seria capaz de modificar diversos arquivos.

**[14:06]** Então isso nos dá um poder, uma força e nos dá uma capacidade de produção muito maior do que alguém que não tem a capacidade de programar. Então nos vemos na próxima aula e muito obrigado.

---

← [Lendo e Escrevendo Arquivos de Texto](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a01-lendo-e-escrevendo-arquivos-de-texto.md) · [Lendo e Escrevendo Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a03-lendo-e-escrevendo-planilhas.md) →
