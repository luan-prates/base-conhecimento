---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 9
titulo: "Testar e implementar o find all genres"
duracao: "13:10"
status: transcrita
conteudo_id: 8028
video_id: "9cd91f4d-a823-4adf-9566-517218bfce99"
temas: []
---

# Testar e implementar o find all genres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testar e implementar o find genre by id](../m12-infrastructure-genres/f338-m12-a08-testar-e-implementar-o-find-genre-by-id.md) · [Testar e implementar o pagination genres](../m12-infrastructure-genres/f338-m12-a10-testar-e-implementar-o-pagination-genres.md) →

## Transcrição

**[00:00]** Agora vamos fazer o nosso próximo teste, próxima implementação também. Deixa eu abrir esse nosso repositor, nosso djano repositor, só pra ver o que a gente tem que fazer agora, que é o djano-local-repositor. Agora a gente pode testar justamente esse find-out. Antes de fazer a implementação, vamos criar o nosso teste. Deixa eu abrir também o nosso teste. Então aqui eu vou recuperar todas as categorias, todos os genres. Primeiramente eu vou persistir alguns no banco, ou seja, alguns genres no banco.

**[00:54]** Depois a gente vai fazer um teste também importante, fazer um que não tem nada de dados, porque normalmente pega inconsistência, ou seja, incoerência de dados. Quando você tem dados, funciona de uma forma, e quando você não tem dados, normalmente, no tipo de implementação, ele passa um bug. É importante testar os dois casos. Então agora eu tenho 10 genres no banco, e eu pego o nosso repositor, tire o nosso find-out, o find-out simplesmente retorna pra mim um array com os dados, e aqui a gente pode ver, por exemplo, um assert-count, pra ver se retornou a quantidade que realmente existe no banco.

**[01:55]** Então assert-count, assert-equals mesmo, ele compara a quantidade que eu tenho, que no caso aqui é a quantidade que eu persisti lá, faço um count nesse cara aqui, a quantidade esperada é a quantidade que a gente tem aqui, no caso esse é 10, poderia passar 10 também, é igual a quantidade que me retornou. Faço um count. Uma das possibilidades. Vamos testar mais alguma coisa? Não. Falo o teste aqui, falhou, tem que falhar mesmo, beleza? E agora a gente faz a implementação. Não precisa verificar se realmente retorna um array, porque a tipagem aqui garante que ele vai retornar um array. Vamos pegar os dados do meu banco, então dígitos móvel.

**[02:46]** Vou montar essa carry aqui. A gente pode testar esse filtro também, ou deixa esse filtro pra testar no end-to-end. Vou fazer ela de forma segregada, essa carry aqui, só pra mostrar as opções. Poderia fazer tudo no micro-linha, ou faço de forma segregada. Por exemplo, agora eu faço o filtro aqui, se filter, se esse valor for diferente do valor de foo, a gente pega a nossa carry e faz um filtro. Aqui eu não recebo qual coluna que é pra filtrar, então vou filtrar, por exemplo, pelo name, vou utilizar o light mesmo. Passo um %% pra testar a correspondência do filtro tanto no início quanto no final do name, e que eu escapo o nosso filtro.

**[03:37]** E por último, eu faço o nosso carry, get, retornar todos os dados. E agora eu retorno o nosso carry e array, onde eu converto esse cara aqui pra array. Então aqui é uma das implementações. Obviamente, podia ter feito tudo isso aqui no micro-linha, mas não faz. Beleza. Então roda aqui de novo o nosso teste. Está falhando, por que? Esperado 10, mas retornou 0 registros. Vamos ver aqui, se funciona a nossa carry.

**[04:25]** Vamos filtrar, se passar, beleza. Passo um get. Assim, vou pegar aqui, o result, da vez que o programa chama de result. O resultado desse get call. E aqui eu faço um result pro array. Roda de novo. Olha lá, passou. Agora eu garantei que tem esse total no banco. Vou fazer um novo teste, onde eu não vou ter nenhum registro no banco. Simplesmente pra verificar. Então aqui eu faço um assert find call. Onde nós não temos dados, então não vou persistir nada no banco. E aqui o assert count. Assert count.

**[05:19]** A gente passa exatamente quanto que esperado. Ou seja, esperado 0 registros. E aqui a gente passa o nosso interior. Que é justamente os valores que a gente tem no banco. Que é o array. Roda esse teste. Está passando também. Ou seja, quando não tem nenhum registro, eu tenho 0 e tem isso aqui pra mostrar. Então funcionou certinho. Se você quiser também testar com filtros, é uma opção. Por exemplo, se você quiser testar com nome. Você pode testar aqui também, ou pode deixar esse teste também lá pro nosso teste de end to end. A gente faz o filtro ali, verifica se está filtrando mesmo. Por exemplo, vou testar agora com filtro. Filtro. Não vou persistir 10, mas no momento que eu for colocar aqui.

**[06:06]** Eu vou colocar aqui um name. Vai ser teste. Para todos vai ter um nome de teste. Então vou inserir 10 com o nome de teste. E vou persistir mais 10. Vou persistir mais 10 com o nome aleatório. Então no total eu tenho 20. 20 cujo nome é teste. E outros 10 cujo nome é aleatório. É o andômico. Beleza. Vamos recuperar todos. A quantidade agora vai ter que ser, no caso, como eu vou passar um filtro. Eu quero retorno 10. Beleza. Vamos aqui no filter.

**[06:52]** Vou passar o parâmetro filter. E o filtro name. Tem que retornar só 10, porque eu estou filtrando. E eu vou fazer esse mesmo teste aqui embaixo. Vou deixar aqui na mesma linha. Só que sem filtro. Aí tem que retornar 20. Agora eu não passo nenhum filtro. Tem que retornar 20. Vou dar aqui. Falhou. Olha. Estou esperando 10, mas retornou 20. Estou esperando 10, mas esse cara aqui está me retornando 20. Talvez o nosso filtro não está pegando. Deixa eu ver aqui. Filter.

**[07:39]** Retorno filter. Nesse aqui a gente tem 20. Vamos fazer um teste aqui. Quer ver? Vou pegar esse nosso result. Vou dar um dedeque só para a gente ver o que nós temos aqui de fato. De novo. Depois aqui com os itens, está realmente retornando 20. Não está aplicando o nosso filtro. Veja. 10. Olha a quantidade de edições aqui. Lá embaixo, até no último. Olha a quantidade aqui. Está vindo de 0 a 19.

**[08:24]** Então não aplicou o filtro. Vamos testar, porque a gente já pegou esse bug aqui. Deixa eu ver se está entrando aqui. Está entrando. De novo. Encaila o nosso filtro. Está indo sim o nosso filtro. Deixa eu passar uma palavra bem diferente. Então só para a gente testar um filtro com... Ou a gente pode também deixar o filtro aqui com o igual, né? Aí sempre vai filtrar cuja correspondência é igual.

**[09:11]** Ignorando o like. O like tem a questão de strict. O próprio DB que a gente teria que trabalhar ali nessas questões. Ou pode deixar o filtro assim. Vamos só fazer o teste para ver o que acontece. Assim. Ainda está retornando 20. Aqui. Então o problema está no próprio like em si. O que a gente pode fazer aqui para pegar o que está acontecendo de character. Eu vou dar um DB nesse cara aqui. Só para a gente saber se realmente está aplicando o filtro ali. Teoricamente é para aplicar. Por algum motivo esse wire aqui não está pegando. Então a gente troca pelo 2SQR.

**[09:58]** Ele vai debugar para a gente qual character aconteceu. Logo de novo. Select from genres. Não está aplicando aquele filtro lá. Olha. O DBCharacter aplica por default porque tem um scope global. Então veja que não está aplicando esse cara aqui. Square. E tem outra coisa também. A gente não utilizou o nosso order. Na character eu lembrei agora. Vamos ver aqui o nosso character. Order. Order by. Como não tem a coluna ali para coordenar. Vou ordenar pelo ID. Pelo name. E eu passo a ordem.

**[10:50]** Vou dar uma olhada para ver. Também não pegou. Que louco. Vamos ver o que fiz de errado aqui nessa implementação. O que aconteceu é que a gente pega eventuais bugs. No caso tem um bug aqui porque não está aplicando nossos filtros. Nem o nosso order aqui. Jal. Deixa eu refazer o SQL aqui de forma mais clássica mesmo. Esse cara aqui eu deixei para o paginate e a gente já fez o teste no paginate e viu que funcionou. Vamos implementar tudo isso daqui. E vamos fazer o seguinte.

**[11:37]** Pega o nosso var result. Fazer da forma clássica. A gente pega o nosso model. Opa. Model. Nosso var aqui a gente vai passar de forma dinâmica. Para lá de baixo. Onde eu passo a função callback. Carry. Aqui é onde eu uso o filtro. Usando o filtro. Aqui eu faço o mesmo que a gente fez aqui do filtro. Beleza.

**[12:23]** E no final faço o nosso get. Ou melhor, nosso toSql. Só para ver. ToSql. Para ver o resultado final dessa carry. Então a gente tem a carry bem clássica. Modo de novo. Agora se aplicou. Beleza. Aplicou agora certinho. Exatamente como precisa. Aqui o próprio get. Posso mudar. E beleza. Então veja que na forma clássica aqui funcionou. Nesse caso aqui. O eloquente do lado vermelho não atendeu. Vou até apagar aqui porque. Modo de novo. Está passando. Então. Chegamos aí em um eventual bug.

---

← [Testar e implementar o find genre by id](../m12-infrastructure-genres/f338-m12-a08-testar-e-implementar-o-find-genre-by-id.md) · [Testar e implementar o pagination genres](../m12-infrastructure-genres/f338-m12-a10-testar-e-implementar-o-pagination-genres.md) →
