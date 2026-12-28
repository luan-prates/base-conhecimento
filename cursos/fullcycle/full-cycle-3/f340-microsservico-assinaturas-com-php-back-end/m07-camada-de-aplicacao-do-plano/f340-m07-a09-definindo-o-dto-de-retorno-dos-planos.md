---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 9
titulo: "Definindo o dto de retorno dos planos"
duracao: "08:51"
status: transcrita
conteudo_id: 12793
video_id: "cdeafdc7-220a-4fab-a66e-a95ec39d79ad"
temas: []
---

# Definindo o dto de retorno dos planos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Criando e testando o caso de uso de listagem de todos os planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a08-criando-e-testando-o-caso-de-uso-de-listagem-de.md) · [Criando um stub de pagination interface](../m07-camada-de-aplicacao-do-plano/f340-m07-a10-criando-um-stub-de-pagination-interface.md) →

## Transcrição

**[00:00]** Então, continuando aqui, o que que a gente vai fazer? No nosso teste, eu vou mudar esse mocker aqui, eu vou definir nele o nosso metafindall, que a gente precisa. Lembrando que tem várias maneiras de trabalhar com o mocker, só que ele precisa ter show, save, então metafindall, maravilha? E, por enquanto, apenas isso, porque se eu vier aqui agora e faço, se eu tivesse feito isso aqui, deixa eu comentar, e venho aqui e chamo o método getAll, então diz repository, getAll, isso aqui me daria um erro, porque esse getAll não foi definido ainda, esse getAll mesmo, coloquei o nome aqui, aliás, a gente vai chamar o paginate, beleza, chamar aqui o paginate, deixa eu até corrigir aqui também, para depois não errar e não esquecer. Então, método paginate, maravilha. Eu vejo que já não dá erro mais, porque existe o nosso paginate, se eu vier aqui agora, vai dar um erro, porque no nosso mocker não definiu esse método paginate, tem que dar erro mesmo. Então, é para tapa read, perfeito.

**[01:21]** Vamos também olhar aqui a relação paginate, veja que ele espera alguns parâmetros, e eu posso garantir que esses parâmetros estão sendo passados, são pontos bem importantes que a gente consegue validar isso. Beleza? Então, por ora, venho aqui e garanto que ele chamou o paginate. Maravilha, já passou. Já estou garantindo que ele chamou o paginate. Ou seja, eu fiz a implementação, para garantir que ele chamou ele, eu venho aqui e faço um times, ou ons, para garantir que ele chamou uma vez. Vai ter que chamar ele pelo menos uma vez, porque se eu vier aqui agora e chamo, por exemplo, outro método, e eventualmente for tendo aquele mocker aí, ele passaria, só que passaria de forma errada, mas aqui eu estou garantindo que realmente mando o nosso paginate. Se eu vier aqui, tem que continuar passando, porque eu chamei ele uma vez. Beleza? Então, a gente está seguindo certinho aqui.

**[02:19]** Aí agora tem as particularidades. Próximo passo. Existem uma série de processos de managem, então aqui é o próximo passo que eu vou tomar agora para seguir bem a risca. Vou pegar esse response, próximo a verificação do Vue, e agora faço a verificação real. Pega esse response e ele precisa ser um instanceof de um DTO que a gente nem criou ainda. Porque a gente já tem um DTO. Olha aqui, a gente já tem um DTO que é esse Output Plan. Agora eu preciso ter um Outputs, que vai retornar todos os planos paginados, que tem uma série de particularidades.

**[03:06]** A gente tem que garantir isso. Vou falar assim, a gente precisa retornar um Outputs Plan DTO. Só que, importou ali para mim, a gente vai ter um Plans DTO. Esse DTO ainda não existe, por isso o erro aqui. Esse DTO não existe, então na próxima etapa a gente cria o nosso DTO. Vou criar o nosso Output Plans DTO. Vou até copiar aqui desse daqui, que vai ser semelhante, com algumas particularidades.

**[03:51]** O que nesse Output a gente vai retornar? Muda muito. Muda muito no sentido de ter mais coisas. Output Plans, o nome da classe. Eu vou pegar aqui, aquele nosso interface. Imagination, que eu dei o nome dela. Veja que ela me deu uma série de coisas que eu preciso retornar aqui. Praticamente eu vou ter essas propriedades aqui. Deixa eu copiar aqui, só para adiantar para a gente. Praticamente eu vou ter isso daqui. Vou identificar esse código. Remova essa palavra Function.

**[04:41]** Precisa. Aqui eu removo isso. Aliás, eu removo tudo isso aqui. Só para declarar nossas propriedades de forma mais fácil. Eu declaro as variáveis. Um Array, esse Array tem que retornar, no caso não a STD Class, mas ele vai retornar o próprio Output que a gente tem. Nosso Output Plans. Cada item vai ser um Output Plans. Aqui o total vai ser um inteiro. Beleza? Vamos ver o que a gente tem aqui.

**[05:28]** Vou trocar esse ponto e vírgula por vírgula. Vou pegar um desses publics. E pronto. Mais alinhados assim. Nesse cara a gente vai retornar o total de itens, a última página, First Page, Total Per Page, Next Page, and Previous Page. Ou seja, vai retornar todas as informações e o nosso Array de Itens tem que ser um Output Plans de TO. Veja que tem uma série de particularidades. Esse aqui já vai falhar. Vai falhar porque está retornando um void, mas a gente espera esse Output Plans de TO.

**[06:20]** Para resolver isso, a gente vem aqui. Ao invés de retornar um void, agora retorna um Output Plans de TO. Aqui por enquanto, vou fazer assim. Só para você passar, retorna new Output Plans de TO. E nela a gente passa o que precisa. Vou passar aqui itens. Vamos passando aqui conforme está me completando para mim. First Page. Veja só que a gente vai ter um outro problema aqui porque o retorno do nosso Mocker não retorna esses dados aqui. Esse é um problema alto que a gente tem que resolver depois.

**[07:08]** Mas por enquanto, vou deixar aqui correto. Vamos ver se tem mais algum. E é isso. Acho que o último parâmetro aqui é o Previous Page. Eu podia ter colocado também o Current Page. Seria uma informação útil. Beleza. Só que aqui a gente vai pegar isso deste Response. Do repositório. Beleza. Veja, já pausou de dar o erro aqui. Mas não vai funcionar porque o nosso Mocker não está retornando esse carinha aqui.

**[07:55]** Então, a gente tem um cenário relativamente complexo aqui para resolver. Veja só. Aqui não tem esses retornos aqui. Mas perceba que a gente já está no caminho. Então, pelo menos já está retornando o DTO. Estou verificando aqui. Você está passando os valores. Então, pode trabalhar com os speeds certinhos. Mas, basicamente isso precisa resolver. Essa questão dos itens aqui. Ele vai retornar para mim um Array de Artefactos de Eclésio. A única coisa que eu vou fazer é converter ele. Cada item aqui deste Array. Em um objeto do tipo Output. Output Plan. Não Output Plans, mas Output Plan. Aqui, olha. Um valor certinho. Beleza. Edit o DTO. Perfeito. Vou identificar aqui esse código.

**[08:41]** Vou identificar aqui também. E é isso que a gente precisa. Então, bora continuar.

---

← [Criando e testando o caso de uso de listagem de todos os planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a08-criando-e-testando-o-caso-de-uso-de-listagem-de.md) · [Criando um stub de pagination interface](../m07-camada-de-aplicacao-do-plano/f340-m07-a10-criando-um-stub-de-pagination-interface.md) →
