---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Banco de dados e repositories"
aula: 3
titulo: "Configurando entidades"
duracao: "13:17"
status: transcrita
conteudo_id: 6207
video_id: "03ab8f0f-e3fa-4ff9-aac2-8dfbb9ed264d"
temas: []
---

# Configurando entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Banco de dados e repositories](f333-m05-banco-de-dados-e-repositories.md)

← [Configurando banco de dados](../m05-banco-de-dados-e-repositories/f333-m05-a02-configurando-banco-de-dados.md) · [Implementando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a04-implementando-video-repository.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai avançar um pouquinho mais e a gente vai começar a preparar a nossa entidade, colocar as tags, etc, pra gente conseguir organizar todo esse processo de comunicação com o banco de dados usando o Golang. Legal? Então nesse nosso caso, o que que nós faremos? Nós faremos o seguinte... faremos o seguinte. Eu vou voltar novamente aqui nas nossas entidades, eu vou colocar job e vou colocar vídeo, e eu quero mostrar a relação entre essas nossas entidades, tá? Somente para você entender, a minha ideia é que uma vez que eu coloco um vídeo, esse vídeo pode tentar realizar o job diversas vezes.

**[00:46]** Então em um vídeo eu posso ter diversos jobs. Na maioria das vezes isso não vai acontecer, mas a gente poderia trabalhar dessa forma. Eventualmente, em uma outra interpretação, eu poderia ter um job que converteria vários vídeos. Mas não é o nosso contexto, tá? Então nesse nosso caso, como eu posso ter acesso, tá, a vários jobs em relação a esse vídeo, o que que eu vou fazer aqui? Nessa parte aqui do meu vídeo, eu vou colocar que eu tenho jobs, legal? E esses jobs, tá, basicamente é um slice de jobs, tá? Basicamente, é um slice de jobs, ou seja, eu posso ter vários jobs aqui dentro, tá? Essa que é a ideia principal. E em relação ao meu vídeo, ao meu job, tá?

**[01:34]** Eu posso falar aqui que eu tenho o meu vídeo ID e o meu vídeo como eu já tinha falado aqui pra gente. O grande ponto agora, tá, que você tem que se ligar daqui pra frente, é que a gente vai começar a rechear essas tags baseada nas colunas do banco de dados que a gente quer trabalhar. Então, por conta disso, toda vez que eu for falar de banco de dados, eu vou aqui, eu vou colocar assim, ó, GoRM. É dessa forma que o GoRM,m vai buscar essas tags e vai saber qual coluna é qual coluna. E nesse meu caso aqui, a gente vai fazer o seguinte, tá? A gente vai fazer o seguinte. Aqui no meu go rm eu vou colocar aqui dois pontos, e aqui eu vou colocar aqui o type, nesse caso aqui do id, é um uuid, tá?

**[02:23]** E é uma primary key tá lembrando pessoal que o uuid ele é um tipo que existe por padrão já no postgres no mysql não existe esse tipo tá agora aqui no output bucket, tá? Eu não preciso nem colocar, porque ele vai pegar esse padrão mesmo. O que mais que eu preciso? No status eu não preciso, no vídeo aqui, esse cara aqui eu não preciso. Agora aqui no vídeo ID eu preciso, tá? No vídeo ID eu vou colocar go rm dois pontos, e aqui eu vou falar o seguinte, olha. A column, tá? No Video ID eu vou colocar GoRM dois pontos e aqui eu vou falar o seguinte, olha a column, tá?

**[03:11]** vai ser referente uma coluna que a gente vai chamar de Video ID vai ser dessa forma como essa coluna vai se portar o type dela também vai ser um UUID tá? E ele também vai ser um not new aqui, somente para garantir que essa parada nunca vai ser em branco. Perfeito? O erro aqui eu não preciso. Updated at, created at. Aqui está tudo em ordem por enquanto aqui para a gente. Beleza? Agora tem uma outra parada aqui que eu queria mostrar pra vocês é o seguinte todas as vezes que a gente for serializar o nosso domínio ou seja a gente quer pegar uma informação no banco de dados e trazer para o nosso domínio e pegar esse dado e transformar em JSON ou de JSON para o dado que a gente precisa a gente pode utilizar uma tag no Golang chamado de JSON.

**[04:05]** E a gente escolhe exatamente como é que aqueles campos vão ser tratados. Então olha o que eu vou fazer aqui somente para facilitar a minha vida. Eu vou colocar aqui uma tag chamada JSON, tá? E aqui o nome desse campo vai ser JobID. Então toda vez que a gente for converter isso pra JSON, esse id vai virar job id. Legal? Aqui no output bucket, esse camarada vai se chamar output bucket path, né? Aqui no status, esse camarada vai ser status com letra minúscula. Aqui no vídeo em si, vai ser apenas vídeo.

**[04:58]** No vídeo ID, eu não preciso de JSON, porque aqui eu vou ter minha estrutura de vídeo e eu não preciso vídeo ID e vídeo juntos, né? No meu formato JSON. No meu error, aqui ele vai pegar o erro por padrão. O created at por JSON eu vou colocar created at. E o updated at eu vou colocar updated at. Legal? Então a gente fez essa parte aqui. Agora, aqui no meu vídeo, especificamente no meu vídeo, a parada vai ser um pouco diferente, tá? No id, tá? Eu vou chamar essa parada de encoded video folder.

**[05:50]** O que você está querendo dizer com isso? Pessoal, quando um vídeo for convertido, o que vai acontecer? Eu quero falar que o ID do vídeo vai ser o nome da pasta que você vai olhar para fazer a chamada do seu vídeo. Ou seja, imagina que eu tenho um vídeo A. Legal? Quando eu converter o vídeo A, esse vídeo vai ter um ID. Esse ID vai ser o caminho da pasta aonde esse vídeo vai estar. Basicamente é isso aí que a gente vai trabalhar. Legal? Então é Encoded video folder. Eu estou chamando o resource ID. Eu vou chamar esse cara aqui de resource ID. O file path.

**[06:36]** Eu vou chamar esse cara aqui de file path. O created at não me interessa nesse caso aqui pra mim e essa parte aqui de job, aqui também não me interessa também e o valid eu não quero validar aqui o valid eu não quero validar porém agora eu tenho que colocar as paradas do go rm então agora eu vou colocar aqui go rm dois pontos e aqui eu vou colocar type dois pontos uuid ponto e vírgula primary key legal? então eu estou falando que esse id vai ser uma primary key legal? outra coisa tô falando que esse ID vai ser uma primary key, legal?

**[07:26]** Outra coisa aqui que eu vou colocar é... Ah, pessoal, eu vou colocar uma variação aqui somente pra você ver. Eu posso colocar assim também, ó, o rm, dois pontos, eu posso colocar tipo assim, ó, type dois pontos, varchar 255. Eu consigo setar qual é o tipo de campo que eu vou trabalhar aqui nesse caso. Eu consigo fazer assim. Certo? O Create Edge eu não preciso aqui. E agora que vem a pegadinha. Aqui a gente vai trabalhar que ela vai ser uma chave estrangeira. Porque eu posso ter vários vídeos e esses vídeos vão estar ligados com essa minha chave do meu job, né?

**[08:11]** Eu vou ter vários jobs e essa chave vai estar ligada com esse vídeo ID. Então, nesse meu caso o que que eu vou colocar vou colocar go rm eu vou colocar assim ó ó e o papo tá difícil digitar foreign, né? Foreign key, dois pontos, vídeo ID. Então isso significa que esse monte de jobs aqui, tá? Vão fazer referência ao vídeo ID que tá em cada job.

**[08:58]** Legal? Então essa que é a ideia principal. E eu vou aproveitar pra vir aqui no meu DB. E aqui no auto migrate eu vou criar essa relação aqui também tá então isso aqui é importante para você aí poder se ligar tá então vou colocar o seguinte olha só prestem bem atenção de ponto DB. Model e aqui eu vou falar que o domen. Job E aqui eu vou falar que o domain.job.addformkey. E aqui eu vou falar que o campo chamado videoid, tá? Esse é o campo videoid. esse é o campo vídeo id aqui no destino dele ele vai se relacionar na tabela vídeos no campo id legal e aqui inclusive eu vou colocar no onde elite Cascade E no on Update Cascade também Então se eu deletar um camarada Ele vai deletar todos os outros Ali pra gente, legal?

**[10:23]** Então agora eu vou conseguir criar essa chave estrangeira. Então eu tô dizendo que no meu job, toda vez que eu tiver um vídeo ID, ele tá fazendo referência ao ID da minha tabela vídeos. Basicamente é isso que tá acontecendo aqui. Eu acho que não tem muito segredo agora pra você. Então agora, tanto o meu job quanto o vídeo, se eu não tive nenhum errinho de digitação ou qualquer coisa, eles já estão um passo a mais de estar preparado aí com o meu processo de trabalho pra eu colocar com vídeos. Tem um ponto extremamente importante aqui na parte da importação. Como eu sei que eu vou trabalhar com Postgres e também com o SQLite, o Go ele tem algo no seu pacote padrão, vamos dizer, que é em relação a... não é nem no pacote padrão, ele tem algo que a gente chama de dialetos, tá?

**[11:14]** O que esse dialeto faz no final das contas? A gente fala qual o tipo de banco de dados, por exemplo, que ele vai poder utilizar, tá? de dados por exemplo que ele vai poder utilizar tá então nesse meu caso eu vou colocar aqui que ele vai utilizar o dialeto aqui no gol rm do ciclo light e você vai entender que eu coloquei esse underline pra caso ele não utilize em uma situação ele não deu um erro falando que eu estou usando a um arquivo é um pacote que eu não importei que eu não estou utilizando um pacote que eu estou usando a um arquivo é um pacote que eu não importei que eu não estou utilizando um pacote que eu tô chamando aqui o gol não deixa ele não compila se você chamar um pacote e não utilizar esse pacote no seu carro no seu no seu camarada está no seu no seu arquivo um outro cara que eu vou trabalhar é o pontoithub.com barra live barra pq aqui pra mim. Legal?

**[12:10]** Então, agora que tudo isso aqui está em tese em ordem, e eu fiz besteira, porque isso aqui, pessoal, vai no arquivo de E eu fiz besteira. Porque isso aqui, pessoal, vai no arquivo de DB, é claro, né? I'm so sorry. Agora que eu tenho isso aqui, agora eu acho que eu tô pronto pra dar o segundo passo, pra ir pro próximo passo. Maravilha, pessoal! Então, agora a gente já deu mais esse passo. Se você perceber, eu tô indo bem passo a passo Bem devagar aqui Mas a ideia principal É que você consiga compreender Todo esse processo de De organização Com banco de dados, tudo isso Dá pra perceber que ele é bem simples, né?

**[13:01]** Você só coloca as anotações Fala quais são as entidades Que você tá utilizando e acabou. Fechou? Então um grande abraço e até o nosso próximo vídeo.

---

← [Configurando banco de dados](../m05-banco-de-dados-e-repositories/f333-m05-a02-configurando-banco-de-dados.md) · [Implementando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a04-implementando-video-repository.md) →
