---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 9
titulo: "Criar e usar helpers no laravel"
duracao: "07:35"
status: transcrita
conteudo_id: 9323
video_id: "6aeffac5-4704-4899-a50b-3c65b319bc00"
temas: []
---

# Criar e usar helpers no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Usar adaptador da api com status code personalizado](../m34-refactor-api-videos/f338-m34-a08-usar-adaptador-da-api-com-status-code.md) · [Usar helpers para refatorar o método update do controlador do video](../m34-refactor-api-videos/f338-m34-a10-usar-helpers-para-refatorar-o-metodo-update-do.md) →

## Transcrição

**[00:00]** Então agora vamos para a nossa polêmica aula sobre helpers. Helpers é um assunto bem complexo porque se eu começo a criar muito helpers aqui, isso fere, de certa forma, até um ponto, os limites do pincode, então pode não ser interessante. Então a gente tem que tomar bastante cuidado para criar um helper, porque ele fica muito jogado. Mas, se a gente olhar esse cara aqui do nosso store, que eu vou refutar agora, toda hora a gente fica fazendo esse if, ou seja, refazendo esse processo, está bem bizarro fazer isso. Então o que eu posso fazer? Eu vou jogar esse problema em um helper, que vai limpar bastante, bastante mesmo esse código aqui. Esse é o grande propósito. Então, eu vou começar a criar um helper, tem casos que criam helpers aqui dentro de próprio app, um arquivo chamado helpers, eu, particularmente, prefiro criar um diretório chamado helpers, e aqui dentro de helpers eu crio um functions, por que eu crio functions?

**[00:58]** A gente cria um helpers de functions, ou seja, funções jogadas aqui dentro. Então bastante cuidado a fazer isso. Então eu crio aqui o nosso functions, eu crio aqui um arquivo PHP, uma boa prática para a criação de funções dessa forma, é, a gente vai utilizar aqui a nossa função file, não file, desculpa, method exists, vai verificar se existe, qual vai ser o nome dessa função. Como o foco é criar esse arquivo aqui, eu vou chamar de getfile, getfilearray, um nome bem específico do que a gente está fazendo ali, o importante é não ter essa função já nas funções globais do Larva, senão vai dar erro, não vai dar erro, vai utilizar as funções globais do Larva, mas por que o nosso method existe, a gente só vai fazer e criar essa função caso ela não exista, temos isso para evitar a recepção.

**[01:48]** Então, method existe, vamos verificar essa função chamada getfilearrayfile, ou getfilearrayfile, um que você quiser. As vezes você pensa em um nome mais criativo ai, o terror, vamos chamar a nossa função, nome da função, que é functionExists, perfeito, então se a função não existir, a gente vai criar a nossa função getfilearrayfile, o que eu vou receber, eu vou falar que eu vou receber algo do tipo do Larva, que é o que a gente está manipulando aqui, para deixar bem restrito, vai ser um tipo uploadfile, que é um limite HTTP, vou falar que tem que ser desse tipo aqui, beleza, file, lembrando que esse valor pode ser NULL, então vou falar que ele pode ser NULL, vou declarar aqui assim e faço um NULL como default, e aqui dentro se ele for NULL, a gente vai trabalhar com o return early, ou seja, retorna cedo, então se esse valor for igual a NULL, então a função é NULL, ou seja, a verificação não existe, e aqui eu faço um return NULL, é importante insertar o tipo de retorno também, vou retornar um array, ou NULL, aí o NULL eu posso deixar assim, ou posso deixar assim, e já vai atender

**[03:35]** a gente, beleza, então recebo um uploadfile, por que eu estou deixando esse parâmetro opcional, porque nem sempre esse valor vai existir, então hoje eu estou jogando toda essa lógica, ou seja, toda essa verificação lá para dentro, vou fechar os arquivos aqui para ficar mais fácil para a gente ver, o teste é importante, beleza, então se não existe o retorno NULL, poderia retornar ele mesmo, mas retorno NULL, tá tranquilo, se existe, eu vou fazer isso daqui, esse array, que é o array que eu vou retornar, eu vou dar um return nesse array, então aqui eu estou pegando o nosso file, pegando o nome original, o temp, o tamanho, o error e o type, perfeito, é o que eu preciso, uma vez a gente criou essa função, se eu quiser utilizar ela de forma global, o que é que eu preciso fazer? Eu poderia ter criado uma façade, não, poderia criar, como eu quero criar uma função, ou seja, um helper, vou aqui no nosso composer, lá onde faz o autoload dele, então cadê o composer, composer.json, vem aqui onde faz o nosso autoload, não o autoload dela, mas o autoload, e aqui eu vou usar o autoload de files, aqui eu passo um array e passo todos os arquivos que é para ele carregar no composer, vamos ter esse arquivo já tem de app, a gente tem que passar aqui o cfd, já tem de app, helpers, com o nome de optimus.http, feito, agora a gente vem aqui no terminal, abrindo com o novo terminal,

**[05:17]** você vai dar o comando composer.autoload, para ele mapear esse arquivo, opa, tem um erro aqui, não conseguiu encontrar esse arquivo, tem de app, helpers, functions, deixa eu ver se alguma coisa está errada, helpers, functions, ok, deixa eu ver se eu mapeei errado aqui, ah tá, aqui eu posso passar simplesmente o path mesmo, porque aqui não é, eu estou passando namespace, direto no meu app, helpers, functions, bota aqui de novo, vamos ver se agora vai estar certo, agora foi, então agora essa função que eu criei aqui, não só ela mas toda a função que eu criei dentro desse arquivo de functions, vai estar disponível aqui para o array global, qual que é a ideia agora, a gente tem nossa função getFileArray, eu vou deixar esse código aqui por enquanto, e eu vou trabalhar primeiramente nesse cara, então eu removo tudo isso, porque essa função retorna ou array ou null, que é exatamente o que eu preciso, então para cá, eu passo simplesmente o file, que é o file do vídeo, que é isso daqui, então só isso, então veja, aquilo de uma enxugada bem interessante, então vou repetir esse mesmo processo para todos os outros aqui, só vou mudar o nome da mídia, ou seja, o nome do request, do file que está vindo, então para esse daqui vai ser o TrailerFile, para esse daqui vai ser o BannerFile, deixa eu pegar os nomes para não ter erro, o ThumbFile e para esse daqui vai ser o ThumbHalfFile, perfeito, agora

**[07:07]** eu posso deletar tudo isso daqui, veja que deu uma enxugada muito, muito boa, pronto, então simplesmente crio o nosso UseCase, faço os valores e faço o nosso ResponseChase, vamos ver se isso daqui deu certo, vem aqui no nosso teste, vou dar um CTRL B aqui, para ficar melhor isso aqui viu, CTRL ALT F para rodar todos os testes do arquivo e passou de primeira.

---

← [Usar adaptador da api com status code personalizado](../m34-refactor-api-videos/f338-m34-a08-usar-adaptador-da-api-com-status-code.md) · [Usar helpers para refatorar o método update do controlador do video](../m34-refactor-api-videos/f338-m34-a10-usar-helpers-para-refatorar-o-metodo-update-do.md) →
