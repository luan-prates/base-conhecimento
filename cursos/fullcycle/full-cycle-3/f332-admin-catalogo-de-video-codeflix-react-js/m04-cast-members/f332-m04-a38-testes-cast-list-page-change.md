---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 38
titulo: "Testes cast list page change"
duracao: "09:06"
status: transcrita
conteudo_id: 9846
video_id: "7eac412b-cdd6-4b87-a850-a18dea787670"
temas: []
---

# Testes cast list page change

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes cast list error state](../m04-cast-members/f332-m04-a37-testes-cast-list-error-state.md) · [Testes cast delete](../m04-cast-members/f332-m04-a39-testes-cast-delete.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Galera, a gente tá dando continuidade aqui a parte de teste, a gente fez o primeiro teste ali já acertando com o nosso server, na parte de membros do elenco, né? E aí, o que a gente vai fazer, a gente vai dar continuidade nessa lista, passando passo a passo tudo que a gente já fez ali na parte de categoria, a gente traz pra membros de elenco também, nessa nossa base de teste sólida, e a gente vai repetir esses testes porque eles são muito parecidos, esses dois módulos, e a gente só vai mudar pouquíssima coisa que for diferente pra cada um, mas a gente com isso deve atingir uma boa cobertura de teste, beleza?

**[00:49]** Então, sem mais delongas, vamos aqui comigo, deixa eu mudar minha tela pra gente ver onde é que a gente parou na aula passada, tá certo? Então olha só, a gente tem aqui algumas funções ainda que precisam ser testados, tá? Então a gente vai testar essas variantes, a gente vai testar essa parte aqui do filtro, a gente vai testar o onPageChange, tá certo? E aí a gente vai testar a parte de delete também. Então, vamos começar aqui já tratando da nossa parte de onPageChange, tá? Porque é uma das coisas que a gente testou no outro elemento também, e é importante que a gente teste aqui também. Pra isso, uma das coisas que foram criadas já, tá? Eu criei uma outra resposta aqui, página 2, idêntico como a gente estava fazendo até na parte de categoria, então eu só mudei aqui o nome e o valor das variáveis pra elas apontarem pra página 2, e pra gente poder recuperar esse nome no teste, tá bom?

**[01:45]** Então com isso, a gente pode vir aqui, e a primeira coisa que a gente vai fazer é a gente vai ter que colocar aqui uma validação, tá? Dentro da nossa requisição agora, porque agora eu vou requisitar... Eu vou requisitar uma nova página, então eu posso vir aqui e utilizar um if com a requisição.url, procurando os parâmetros de busca ali, page, ele vai ser igual a 2, e a gente vai dar uma resposta como JSON, agora o meu castMemberResponsePage2, e aí eu vou fazer o import dele de dentro dos meus mocks. Perfeito, agora o meu handler já tá preparado pra lidar com essa parte do que que a gente vai fazer caso eu requisite uma nova página, então eu vou vir aqui agora, e aí eu vou tratar o ShoulderHandlePasteHand, e aí vamos vir aqui, ela vai ser uma função assíncrona, e dentro dessa função agora, o que a gente vai fazer, a gente vai renderizar com os providers, tá?

**[02:57]** Ali o nosso castMember, então a gente vai dar aqui um HandlerProvider castMember, a gente vai esperar que o meu elemento esteja carregado, então a gente vai dar um await, awaitFor, e aqui a gente vai ter o nome de teste, esperar que esse nome esteja carregado, logo em seguida a gente vai vir aqui e procurar o botão de próximo, lembrando que o botão de próximo ele tá ali como um KeyboardArrowRightIcon, tá? Então aqui a gente vai pegar pelo teste ID, isso aqui tá vindo do Material.UI, tá bom? Eu vou assinar esse carinha como se fosse o meu botão de próximo ali, o meu NextButton, a gente vai dar um click nesse NextButton, e aí eu espero, tá bom?

**[03:43]** A gente vai dar um awaitFor, e eu espero que o resultado, tá? Esteja na minha página 2. Pra fazer ali naquele esquema do TDD eu vou botar um note aqui, eu espero que esse teste fale da primeira vez, e aí a gente pode acompanhar o resultado aqui. Perfeito. Então aqui uma das coisas boas é que ele já mostrou que eu tenho de fato um elemento aqui com o nome test2, e aí se a gente vier aqui embaixo, tá? A gente vê toda a parte de renderização que ele trouxe pra gente, caso você queira debugar a gente já mostrou ali, a gente tem uma função aqui de debug, tá? Que a gente pode tá utilizando, e essa função vai imprimir a StateTree, o ComponentTree completo pra gente. No nosso caso eu já sei que tá sendo renderizado corretamente, o que a gente vai fazer no caso é simplesmente vir aqui e esperar que esse elemento esteja no documento.

**[04:47]** E aí ao salvar aqui, olha só o nosso OnRenderPageChanger funcionando bonito, lindamente. O nosso teste agora tá 60% de coverage, e aí a gente já tem um aumento considerável, um aumento bacana aqui. Bom, vamos fazer mais um teste. A gente pode fazer a mesma coisa pra parte de filtragem também, então eu vou vir aqui agora, e a gente vai tratar a modificação do filtro. Então, eu quero ter um it aqui, que ele vai trazer, shouldHandleFilterChange, e aí nesse FilterChange a gente vai fazer o seguinte, a primeira coisa é a gente vai renderizar com os Providers, depois a gente vai vir aqui e dar um await.

**[05:42]** Opa, await foi, e aí a gente espera que o teste esteja no documento, esse é o primeiro passo. Depois a gente tem que trazer o input do tipo text ali do search, então a gente vai vir aqui pra trazer nosso input complaceholder do tipo text. Logo em seguida, na sequência, a gente vai dar uma modificada no valor desse input, eu quero que ele seja teste2, e aí o que a gente vai fazer pra finalizar é verificar se o nosso progressbar, se o nosso loading está no documento, porque é isso que vai acontecer, eu vou ativar o loading ali, e aí eu quero verificar se esse loading vai aparecer ou não no meu teste.

**[06:31]** Pra isso, eu vou vir aqui e fazer da mesma forma, vou colocar o note na frente, vou rodar esse teste, vamos ver o que ele vai trazer pra gente. Olha só, ele não conseguiu encontrar um elemento com essa role progressbar, vamos ver o que pode estar dando errado, vou voltar. Bóra. Isso, então deixa eu dar uma olhada aqui, vamos debugar, a gente está renderizando corretamente, a gente está esperando pra que a string text esteja no documento, depois a gente tem aqui o nosso search sendo ativado basicamente, e logo em seguida eu tenho aqui o nosso evento.

**[07:25]** Então vou mudar aqui, vou colocar teste, e a gente vai continuar tendo o nosso await for aqui, e eu só espero que o nosso progressbar esteja no documento aqui, vou mudar ele aqui, com isso o nosso teste deve passar. Perfeito, então, show de bola, agora a parte de filtragem já está basicamente testada, então a gente já conseguiu fazer a testagem do filtro, e com isso a gente vai, pra essa aula não ficar muito grande, a gente vai encerrar antes de fazer as verificações de deleção.

**[08:13]** Beleza, então galera é isso, eu vou ficando por aqui, eu espero que você tenha curtido a aula, tá certo, é muito importante que você mande as suas dúvidas, então se ficou alguma dúvida, se ficou alguma coisa que não ficou muito clara, manda pra gente, me adiciona em todas as redes sociais, é vitormlnk, em todas elas você vai me encontrar com essa arroba. É muito importante que você mande feedback, pra gente saber o que está sendo legal, quais são os outros conteúdos que você quer que a gente aborde, até a maneira como a gente está trazendo as aulas pode ser modificado, então eu conto muito com o feedback de vocês também, tá, me adicione nas redes sociais, me fale o que você está achando, a gente está terminando aqui agora já a parte de cobertura de teste, então a partir daqui, quando a gente finalizar, a gente já vai partir pro próximo modo, tá bom, então é isso, eu espero que você tenha gostado, eu vou ficando por aqui, mas eu vejo você no próximo, até mais.

---

← [Testes cast list error state](../m04-cast-members/f332-m04-a37-testes-cast-list-error-state.md) · [Testes cast delete](../m04-cast-members/f332-m04-a39-testes-cast-delete.md) →
