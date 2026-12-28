---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Índices filtros e groupby"
aula: 2
titulo: "Operações com índices"
duracao: "04:18"
status: transcrita
conteudo_id: 1609
video_id: "1e877b30-2a14-46ba-92ad-82f9373c4a34"
temas: []
---

# Operações com índices

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Índices filtros e groupby](da08-m04-indices-filtros-e-groupby.md)

← [Iloc e Filtros](../m04-indices-filtros-e-groupby/da08-m04-a01-iloc-e-filtros.md) · [Índices multiníveis](../m04-indices-filtros-e-groupby/da08-m04-a03-indices-multiniveis.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Agora vamos analisar um pouquinho mais alguns detalhes sobre os nossos índices. Então, quero apresentar algumas funçõezinhas extras para que vocês consigam substituir, manipular, trabalhar com o índice como um todo. Dentro do pandas, a gente pode procurar pelo nosso índice ou pelas nossas colunas facilmente utilizando o df.index ou o df.columns. A gente poderia simplesmente colocar e a gente tem aqui uma lista com esses valores, que é caso a gente queira trabalhar, dar uma manipulada, procurar alguns valores. Esses dois atributos aqui são bem úteis. Existe um método que a gente pode utilizar chamado resetIndex. Se eu uso ele naturalmente, olha o que acontece. Ele simplesmente joga o meu índice para fora. Isso aqui, agora ele criou uma coluna chamada índice e colocou os valores aqui e substituiu todos os valores que antes estavam dentro do índice por um número bem simples de 0, 1, 2, 3, 4.

**[00:52]** Mas lembrem que eu comentei anteriormente, se por ventura vocês executarem uma função do pandas e vocês virem como resposta algum DataFrame, muito provavelmente não foi feita uma alteração no valor real. A gente sempre precisa utilizar o iloc, ou seja, ele fez uma cópia do nosso DataFrame, nos devolveu ele com o retorno final, com a operação que a gente pediu que fosse aplicado, mas ele manteve aqui o original. Então, se vocês virem aqui o original, a gente vai ter o DataFrame intocado. Para que a gente possa fazer isso, eu viria aqui e simplesmente jogaria o inplace igual a true. Eu não vou fazer isso, aliás, eu até vou, vou até mostrar para vocês, depois eu mostro como é que a gente volta nessa situação aqui. Então, a gente tem aqui agora o meu DataFrame naturalmente. Reparem que essa função, quando eu executei ela com o inplace igual a false, houve um retorno, agora não houve retorno, ele já fez a operação direta, não nos disse nada.

**[01:43]** Ele disse assim, está feito, fiz o que tu pedi. O meu DataFrame agora está alterado. Para devolver a condição original, eu poderia utilizar o método setIndex. Eu vou passar aqui um dos atributos, o nome da coluna na qual eu vou querer voltar. Poderia aqui passar o inplace, então se eu rodar novamente, ele não fez a alteração DataFrame. Olhem aqui, a gente tem o valor dele. Então, para isso, novamente, eu vou usar o inplace igual a true. Então, o inplace está presente em praticamente todas as funções do Pandas. Vai ser bem útil para a gente conseguir entender quando eu quero fazer uma manipulação numa cópia ou nos meus dados. É uma ferramenta a mais que a biblioteca nos dá. E é claro, vocês poderiam substituir os índices por até, inclusive, algumas das colunas que estão aqui. Ou mesmo criar alguma outra lista, adicionar a lista por fora.

**[02:30]** Vou mostrar um exemplinho bem simples aqui que tem na apostila. Seria assim, vamos supor que a gente crie uma lista de strings. Eu fiz de uma forma bem peculiar, eu coloquei alguns nomes de estados, Novaericanos aqui. Dei um split e ele selecionou e cortou essas strings, fez desse jeito. Eu poderia simplesmente vir no meu DataFrame, colocar aqui novo index, dizer que ele vai ser igual à lista. A única necessidade que o Pandas pede é que essa lista aqui tenha um tamanho igual à coluna que a gente tem, para ele conseguir encaixar ali dentro. Se eu ver o DataFrame, ele está desse jeito. E eu poderia utilizar aqui, por exemplo, um set index, passar um novo index. Só que reparem, olha o que vai acontecer. Ele vai jogar para fora o nosso novo index. O index antigo que a gente tinha simplesmente foi deletado.

**[03:17]** Então, uma coisa que a gente pode fazer anteriormente é, eu vou usar um reset index, ou seja, até esse ponto marcado aqui, ele vai pegar o meu índice, criar uma coluna, colocar ele para dentro e vai guardar essa informação e depois ele vai definir o novo set index. Então, olhem a diferença de rodar sem reset index e com reset index. A gente tem esse valor aqui e se eu executar, agora a gente tem um index salvo, porque ele foi preservado ao utilizar o reset index depois. Então, tudo vai depender de como vocês querem manipular os índices de vocês. Esse conjunto de aulas aqui são muitas ferramentas. Eu estou apresentando uma ferramenta, como se estivessem sendo vocês culinária, só que eu apresento assim, aqui eu tenho uma faca, aqui eu tenho um garfo, aqui eu tenho um pote, aqui eu tenho um abridor de não sei o quê. São todos os usos de ferramentas que pode não parecer que fazem tanto sentido nesse momento.

**[04:05]** Para que serve essa ferramenta aqui ou para que serve essa? Vão ter uma sessão de projetos que eu vou desempenhar depois, mas vocês mesmo podem tentar pegar alguns conjuntos de dados e já ir praticando com calma, beleza? Então, até a próxima aula.

---

← [Iloc e Filtros](../m04-indices-filtros-e-groupby/da08-m04-a01-iloc-e-filtros.md) · [Índices multiníveis](../m04-indices-filtros-e-groupby/da08-m04-a03-indices-multiniveis.md) →
