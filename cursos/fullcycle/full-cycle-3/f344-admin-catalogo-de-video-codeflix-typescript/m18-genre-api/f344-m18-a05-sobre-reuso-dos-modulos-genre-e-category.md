---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - API"
aula: 5
titulo: "Sobre reuso dos módulos genre e category"
duracao: "07:00"
status: transcrita
conteudo_id: 11947
video_id: "03ed16e3-a82e-495a-97c3-83aca24706ec"
temas: []
---

# Sobre reuso dos módulos genre e category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - API](f344-m18-genre-api.md)

← [Criando controller de genre](../m18-genre-api/f344-m18-a04-criando-controller-de-genre.md) · [Dto de genres](../m18-genre-api/f344-m18-a06-dto-de-genres.md) →

## Transcrição

**[00:00]** Salve das belezas, continuando a nossa saga aqui no nosso CodeSix, ou seja, vindo do catálogo. Na última aula que a gente viu ali o controller de gênero sendo criado, apareceu uma situação interessante com o Nest, e é assim que a gente vai ganhando usabilidade, que o gênero acaba dependendo de categoria, porque ele vai acessar o repositório de categoria. E aí, a gente teria que registrar o serviço do repositório de categoria dentro do módulo de gênero, e isso seria muito ruim, porque a gente teria um registro lá no módulo de categoria e outro no de gênero, fazendo com que, se tiver qualquer mudança ali no construtor, nas dependências, aí eu vou ter que ir para dois lugares, e a gente acaba espalhando lá para o vídeo também, que depende de categoria, então isso é muito ruim.

**[00:57]** Por isso que nós temos módulos no Nest, para que esses módulos sejam reaproveitáveis. Então, vamos dar uma olhadinha como ficou. Eu mostrei isso na última aula, mas agora que a gente tem mais tempo, na verdade, não é só do repositório de categoria, mas aquele serviço de validação também. Inclusive, eu vou aproveitar nessa aula, para poder fazer a mudança, estou em busca de um nome bacana, eu acredito que, vou colocar aqui, em Database, poderia colocar DB, mas eu não quero colocar de forma abreviada. Acho que esse nome Storage, ficou um nome genérico, apesar de ser um Storage, acho que mais específico vai ser melhor.

**[01:52]** Então, a gente já mudou aqui. Agora, aqui também, ele já fez a mudança, então você tem que mudar aqui. Pronto. Vamos dar uma olhadinha nos testes, a gente confia nessas modificações, porque a gente salva aqui, e está tudo passando. Foi de bola. Dentro do módulo de categoria, nós temos o registro do repositório, porque nós passamos aqui os providers de repositório, e agora o de validação também. Como agora eu tenho necessidade de que outros módulos enxerguem o repositório de categoria, enxerguem o serviço de validação, então nós podemos exportá-los, ou melhor, nós devemos exportá-los, porque sem esse export aqui, não adianta nada eu chegar no módulo de gênero, e colocar esse módulo aqui, porque na hora que eu for puxar, inclusive eu acho que nas últimas versões do Nest, ele até fala, olha, você exportou, deixou que o serviço seja exportado lá do módulo?

**[03:12]** Se não, dá uma olhadinha lá, porque é como se isso aqui fosse a permissão do que outros módulos podem ver, esse export serve somente para isso. Mas o legal desse reúso de módulos, é porque no momento que eu faço um import aqui, olha que interessante isso, a gente vê, por exemplo, que no módulo tem os controladores, aí não correria o risco do Nest fazer o registro novamente das rotas, não, ele não vai fazer, o legal é isso, é que ele vai dar atenção somente para providers e para os importes que tem providers lá.

**[03:58]** Porque, olha só, dentro do genres módulo, eu não tive que especificar aqui o category model, porque já está em categories módulo. Se eu não tivesse feito isso aqui, eu teria que passar manualmente, seria muito ruim, né? Então, os módulos são importantes porque eles organizam, eles escondem detalhes que, no caso aqui, o gênero, o gênero não está interessado nesse category, ele está interessado indiretamente no category model, mas ele quer saber como isso é registrado. Ele também não quer saber como que o repositório de categoria está registrado, ele só quer usar.

**[04:46]** Então, eu pego aqui o módulo e coloco lá. Então, ele pega e registra esses serviços para a gente poder acessar localmente aqui no nosso módulo, tá? Então, ele vai habilitar o category model ali para o gênero e vai habilitar a validação e o repositório também que são os únicos dois. O módulo de gênero não consegue acessar caso de uso, porque eles não estão aqui em export. Então, vai acabar fazendo aqui com que a gente possa usar em providers de gênero, eu posso usar o repositório de categoria e aqui o repositório.

**[05:33]** Isso aqui também tem que mudar, né? Colocar categories que existem em database. E o bom disso aqui também, na hora que você está fazendo essas mudanças, é que elas já vão ser refletidas aqui porque as ideias hoje conseguem fazer essas mudanças de forma automática, né? Então, esse cenário, ele é muito comum. A ideia do Nestle é justamente essa, que módulos vão se reusando e tal, e aí a gente chega mais uma vez em certas preocupações, porque muitas vezes você precisa de um módulo, mas você vai carregar os serviços desse módulo só em determinados momentos ali da sua aplicação, dependendo do que for acionado.

**[06:24]** Então, a gente pode fazer aqui um conceito de lazy mode também, que é outra coisa que nos ajuda a trabalhar com performance. Nesse caso, eu não preciso implementar lazy mode, mas quando você vai tendo uma aplicação que vai crescendo e tudo mais, quando ela faz o booting, ela vai carregando tudo. E muitas vezes esse tudo, pode ser que você está utilizando muita memória, processamentos necessários, e você vai carregando os módulos sob demanda, no momento que de fato você necessitar ali dos serviços do módulo. Então, pessoal, vamos seguir na nossa saga, é isso aí, e até a próxima.

---

← [Criando controller de genre](../m18-genre-api/f344-m18-a04-criando-controller-de-genre.md) · [Dto de genres](../m18-genre-api/f344-m18-a06-dto-de-genres.md) →
