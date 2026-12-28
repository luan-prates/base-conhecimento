---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 88
titulo: "Implementando a remoção de relacionamentos"
duracao: "10:35"
status: transcrita
conteudo_id: 10159
video_id: "02b7fc0d-928d-4b5c-88ca-8c4ddb092a8e"
temas: []
---

# Implementando a remoção de relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando update do video com relacionamentos alterando os relacionamentos](../m16-videos-use-cases/f336-m16-a87-testando-update-do-video-com-relacionamentos.md) · [Testando o update do banner no UpdateVideo](../m16-videos-use-cases/f336-m16-a89-testando-o-update-do-banner-no-updatevideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E vamos prosseguir então, né? Na última aula a gente viu que ele ficou ali, né? Nosso teste não estava passando, por quê? Porque ele não estava zerando os relacionamentos, não estava removendo os relacionamentos, né? Quando eu passo uma lista vazia, ele estava mantendo. Aí a gente vem aqui no nosso Update Vídeo, só para ver o que está rolando, né? Então, se a gente vier aqui, na hora de executar, a gente vai ver o seguinte. Ah, bom, validei, beleza. Abre o repositório Update, opa, aqui, Validate, and add relations, né? O que eu estou verificando? Se a contagem é maior do que zero. E, na verdade, não deveria ser isso, né? Se eu vier aqui no Input, a gente pode ver que esses carinhas são Nullables, né?

**[00:46]** Então, se for diferente de Null, já é o que eu preciso. Não se a contagem for diferente de zero, ok? Então, vamos lá. O que eu preciso fazer aqui, na verdade, então, é Input Generals, Generals Ids, IsNotNull. Se não for Null, eu já entro aqui. E aí eu já faço Validate Generals Ids, porém, eu só vou fazer Validate Generals Ids se tiver Generals Ids. Então, aqui sim, eu faço Input.GeneralsIds.Count, e agora eu já sei que tem maior do que zero. E se for maior do que zero, vou lá e valido. Aí, na sequência, faço um RemoveAllGenerals, e faço aqui, né, para cada um, a adição de um General, se é que ele tem, né? Então, aqui nem...

**[01:39]** Eu até poderia... Vamos pensar aqui. Na verdade, eu poderia fazer o seguinte, né? Posso inverter esse cara aqui. Então, eu vou esse cara para cima. E aqui, esses dois carinhas de baixo, eles só vão acontecer se a gente tiver Generals, né? Então, aqui. Joguei esse carinha para cima, e aí, já removi. Então, aí, se tiver, eu valido e adiciono. Vamos ver aqui. O nosso erro, ele era bem o General, né? OutputGeneralsToBeEmpty. Vamos ver agora se vai resolver o nosso erro aqui. Ah, já foi para o Categorias. Então, quer dizer que o General deu certo. Porém, só para garantir, vamos rodar aqui e ver se todos os outros testes continuam redondinhos, né? Beleza, todos continuam, somente esse. Então, a gente faz a mesma coisa para os próximos.

**[02:25]** Aqui também, na verdade, não é mais Categorias.ids, né? É Count. Aqui, a gente já faz o IsNotNull. IsNotNull. Ok? E aqui, a gente faz If InputCategorias.ids. Maior, opa, Count, né? Count maior do que zero. Aí, eu executo esses dois carinhas aqui. O Remove eu vou chamar de qualquer forma. Então, eu já posso remover ele daqui para sair para cá. Opa! Para sair para cá, na verdade, né? Ok. Ah, belezinha, esses carinhas aqui estão. Vamos seguindo para o de baixo. Mesma coisa, removo esse cara aqui. CatchMembers, na verdade, agora tem que ser IsNotNull.

**[03:12]** Vamos lá. IsNotNull. Seguindo, aqui eu faço um If, né? Boto esse cara lá dentro e faço aqui. Então, If Input.CatchMembers.ids.Count. Maior do que zero. Opa, maior do que zero, né? Maior do que zero, não dá certo. Pego esse cara, coloco aqui. Esse carinha aqui vai para fora. Ok. Ok, ok, ok. Penso que é isso. Então, vamos rodar o nosso teste para ver. Bom, tudo passou, bonitinho. Então, acredito que está tudo certinho. E só para a gente garantir, vamos fazer um último teste que vai ser o seguinte. Vai ser pegar...

**[03:59]** Bom, e se eu passar Null, né? Porque agora o Null aqui eu ainda não testei. E se eu passar Null, eu quero que continue tudo como estava antes. Quero garantir que continue tudo como estava antes quando eu passo Null. Então, a gente vem aqui no nosso Aplicativo de Teste e vai ter mais um teste. Apesar de eu não ter falado, mas agora fazendo ali, eu pensei. E a gente realmente precisa de mais um teste aqui. Update videos with relations. Without... Sem passar os relacionamentos, né? Update videos with relations. Keep relations when not receive... When receive Null.

**[04:44]** É, quando receber Null nos relacionamentos. When receive Null in relations. Ficou meio grande aqui. Fique à vontade se quiser escolher um nome melhor, né? Mas update videos with relations, atualizando vídeos com relacionamentos. Mantenha os relacionamentos quando recebe Null nos relacionamentos. E, poxa, como assim quando recebe Null nos relacionamentos? Quando acontece isso aqui, né? Aqui... Cadê o nosso input? Input... Aqui. E, na verdade, aqui eu não passo nada. Ou passo Null, né? Vamos ver se eu não passo nada o que ele vai fazer. Ele vai manter Null. Então, se eu não passar nada aqui, ele vai... Mas pra ficar explicito, né? No teste, eu vou pôr Null aqui só pra ficar bem fácil de entender no teste. Então, aqui, diferente do que eu fiz antes, eu tô passando Null.

**[05:30]** Então, é pra ele nem alterar. Só que eu acho que aqui ele não aceita. Aceita sim. Deu certo, beleza. Continuando aqui. Mesma coisa aqui debaixo. Na verdade, aqui embaixo... Eu quero que o Generous... Aí eu posso até puxar o que eu tinha lá antes, né? Vou puxar esse cara aqui. Esse cara aqui. Que agora eu quero realmente fazer uns testes ali. Então, esses carinhas aqui... Eu volto com esse cara. Porém, ao invés de eu testar, né? Que o Generous select fazer isso. Eu vou testar direto com o meu exemplo-vídeo. exemplo-vídeo.generous Ok, tem que bater.

**[06:17]** Aqui também. exemplo-vídeo.categories Aqui também. exemplo-vídeo.cache-member exemplo-vídeos.vídeo, na verdade. exemplo-vídeo.cache-member Belezinha. Verificar se está com... Se o áudio pôde continuar batendo com o que a gente passou. Também... General Repository... É para ele não ter chamado? Não ter chamado? Realmente não é para ser chamado. Aí aqui, o nosso Repository Update... É para ele passar com os mesmos carinhas que a gente já tinha. Então, aqui novamente eu vou precisar... Verificar se está batendo. vídeo-generous Aí o count tem que ser... Igual ao nosso...

**[07:06]** exemplo-vídeo.generous Belezinha. E... vídeo.generous.all E aí aqui, a gente... exemplo-vídeo.generous.contains Esse cara. Esse ID. O que será que ele está fechando aqui? Está certinho? O que ele deu errado no de cima, será? Ah, tá. Só o count, né? ponto-count. Ok. Vamos ver isso por debaixo. Esse cara aqui... Ele tem que bater com o nosso exemplo-vídeo... ponto-count.

**[07:51]** Opa! ponto-categories. ponto-count. Ok. E o nosso cara de baixo... tem que bater com... vídeo.categories. Aí a gente coloca aqui... todos, né? Tem que bater aqui com o nosso... ID. Tem que estar lá no exemplo-vídeo... ponto. Esse daqui é o nosso categories. categories.contains Tem que conter o ID ali que a gente passou. Aí novamente. E... Debaixo aqui tem que bater com o count também. exemplo-vídeo. Esse é o cash-members, né? cash-members.count E ele tem que bater...

**[08:43]** com o count que a gente já passou. E novamente. vídeo.cash-members.all Todos eles, né? E aí eu passo o ID aqui. Vai ser o... exemplo-vídeo. Opa! Esse é o cash-members mesmo. ponto-contains E aí a gente verifica se contém esse ID que a gente passou aqui. E bom. Em tese é isso. E aí no final a gente verifica se não tinha feito um chamado. Então, é isso. Eu estou passando aqui. Aqui a gente poderia pôr um var, né? var E aí... Eu estou passando aqui um vídeo que tem relacionamentos.

**[09:28]** Estou passando os relacionamentos do input como NULL. Eu espero que não altere nada dos relacionamentos. Vamos testar? Vamos testar já junto com toda a galerinha aqui. Todos os testes. Pra ver se não quebrou nada, né? E boa. Tudo passando. Então, bom. Se eu já tenho um vídeo ali com relacionamentos e eu acabo passando os relacionamentos também ele vai subscrever aqueles relacionamentos antigos. Se eu tenho um vídeo sem relacionamento, passo os relacionamentos ele vai criar novos relacionamentos para aquele vídeo. Se eu tenho um vídeo que tem relacionamentos e eu passo inputs vazios com listas vazias ele vai zerar as listas de relacionamentos que o vídeo já tem.

**[10:15]** E se eu passo NULL ali no input e o vídeo tem relacionamentos ele não vai alterar nada nos relacionamentos. Então, é isso mesmo que a gente precisava. E é isso aí. Então, bom. Mais uma aula fechada. E acho que com esses relacionamentos a gente fechou tudo. Nas próximas aulas a gente parte para a questão das mídias. Beleza? Obrigado por estar comigo mais uma aula. E até a próxima. Valeu. Abraços, hein?

---

← [Testando update do video com relacionamentos alterando os relacionamentos](../m16-videos-use-cases/f336-m16-a87-testando-update-do-video-com-relacionamentos.md) · [Testando o update do banner no UpdateVideo](../m16-videos-use-cases/f336-m16-a89-testando-o-update-do-banner-no-updatevideo.md) →
