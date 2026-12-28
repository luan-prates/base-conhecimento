---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 4
titulo: "Teste de integração e implementar o método de inserir com relacionamentos"
duracao: "09:22"
status: transcrita
conteudo_id: 8834
video_id: "21bdf113-df91-468e-83ac-4d2024127176"
temas: []
---

# Teste de integração e implementar o método de inserir com relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração e implementar o método de inserir do repositório](../m28-repositorio-de-video/f338-m28-a03-teste-de-integracao-e-implementar-o-metodo-de.md) · [Validar consistência da entidade retornada do repositório](../m28-repositorio-de-video/f338-m28-a05-validar-consistencia-da-entidade-retornada-do.md) →

## Transcrição

**[00:00]** Então, agora o que a gente vai fazer? Nós vamos inserir novamente uma entidade de vídeo no banco para ver como vai funcionar a nossa repositória e já trabalhar com relacionamentos aqui para ver como vai funcionar a nossa dinâmica. Então, o que a gente pode fazer? Por ora vou simplesmente copiar e duplicar esse método aqui, depois a gente pensa em formas de evitar essa parte ficar duplicando. E principalmente, trabalhar talvez com o dado aprovado e a gente repensa depois. O importante é ir desenvolvendo, seguir nossa linha de ações e depois a gente volta refatorando. Inserir com relacionamentos. Então, para inserir aqui agora, o que eu vou fazer? Eu vou persistir algumas categorias no banco. Como a gente persiste? Vou criar uma Factor. Então, pega a nossa categoria. Nossa Model categoria. Factor. Eu vou criar agora 4. 4 categorias. Perfeito. Vou inserir alguns Generals também. Generals. E alguns Cast Members. Beleza. Eu pego o nosso Model General. Vou importar os Models de uma forma que fique mais organizado. Importou a categoria. Errado. Importa agora o General também. E

**[01:52]** o Cast Member. Pronto. Depois de ter nossos Models, agora basta simplesmente criar os dados deles. Então, o General. E aqui eu pego o nosso Cast Member. Beleza? Então, inserei 4 de cada um, só para a gente conseguir relacionar aqui. E como que eu relaciono então? Eu pego nossa entidade. Eu podia utilizar o Builder também, daria certo. A gente tem um Builder que constrói essa entidade. Aí eu faço o For Each, relacionar as categorias. Se precisar só utilizar o Builder, depois a gente pode pensar em fatorar isso aqui utilizando o Builder. Fica mais interessante. Vou pegar as categorias que foram persistidas. Jogo para dentro de categoria. Agora que eu pego a nossa entidade, para cada categoria que eu tenho, ele vai pede categoria, ID, e eu passo o ID da categoria. Então, categoria, pede categoria, ID. Passo esse simbismo aqui para categorias, para Generals, e para Cast Member.

**[03:05]** Ok, eu vou chamar Edge, Cast Member, Edge, Container, o Edge, General. Perfeito? Então, você já criou a nossa entidade, relacionei com os IDs, mandei inserir, verifico se ela existe no banco. A gente já fez essa sessão antes, mas eu vou fazer novamente. E eu vou verificar se inseriu também nas tabelas Pivot. Então, vou fazer um Assert Database Count.

**[03:51]** Então, eu vou verificar. Agora, se na tabela de, por exemplo, a que faz o Pivot entre vídeo e categoria, que é a categoria vídeo, existe uma quantidade de 4. Então, tem que ter 4 registros. Esse é essa posição mesmo, Assert Database Count, Table, e a quantidade. Perfeito, é isso. O próximo é de General, e por último, Cast Member. Então, em ambas tem que ter 4 registros. Maravilha. Vou acordar que vai falhar. Falhou, porque eu vejo que a quantidade não está batendo nas nossas sessões, e vamos agora fazer a simulantação.

**[04:52]** Ou seja, aqui no método insert do repositório, agora a gente precisa inserir também os relacionamentos. E os relacionamentos aqui, eu posso fazer diretamente aqui, já que é simplesmente uma relação, 3 relações, poderia fazer diretamente aqui, mas eu vou precisar repetir esse mesmo código no Update, porque aqui no Update a gente também recebe as categorias, recebe o gênero, etc. Então, a gente precisa ter os 5 em todos os casos, que o contrato entre o nosso Back-end e mais o Front-end, garante que, mesmo no Update, ele vai me dar esses dados, aí eu vou simplesmente sincronizar, fica até mais fácil aqui para mim. Então, o que a gente pode fazer? Vou criar aqui embaixo, seguindo o código limpo e tudo mais, em Code, que manda você declarar códigos que você vai utilizar para baixo, eu criei um protegido, função protegida, método protegido chamado Add, por exemplo, Ids, que aí a gente vai colocar lá as categorias, gêneros, castmembers, um Add Relationship, por exemplo, aí eu vou receber a própria entidade, Entity, vou receber a entidade, e ele completou aqui para mim, vou ver se ele completa de novo, perfeito, eu pego a nossa Ent shock aqui, eu não vou pegar, a verdade é que eu vou receber não a entidade, eu preciso receber já o Model, o Video Entity, nem o Model na verdade, que já é o Model do Eloquent, eu vou mudar aqui esse nome de Entity para, eu preciso de duas coisas, eu preciso do meu Model, e eu preciso

**[06:44]** da Entity, eu realmente vou precisar da Entity, eu não vou retornar nada, vê, ele mais caga aqui do que ajuda, Model, Categorias, Entity, beleza, lembra que esse é o Model do Eloquent mesmo, então eu estou se cruzando com as categorias, beleza, gêneros, castmembers, aqui está ok, só aqui, que é a nossa Entity, e já me retornou rei, então não precisa retornar rei, não é isso, create, já que eu estou criando, ou sync, perfeito, eu passo o Model, ok, então o que é o meu Model, é isso daqui, agora aqui, eu vou chamar o nosso método, sync, aí eu passo o Model, é isso daqui, eu passo minha Entity, isso aqui, isso que eu mesmo faço lá no Update, para não repetir a mesma lógica que no Update, aqui, perfeito, vamos olhar aqui, ver se tem algum bug, olha, não está passando, Categories não encontrado na nossa Entity vídeo, agora deixa eu ver, eu acho que lá tem um getCategory, será que tem isso, deixa eu ver,

**[08:31]** esse cara não foi encontrado, por que? eu não conferir a nossa Entity vídeo, CategoriesId, vamos ser diferente, CategoriesId, CategoriesId, CategoriesId, CategoriesId, é isso, encontro de novo, e voilá, passou, então veja que a gente inseriu e persistiu também os relacionamentos, exatamente o que a gente precisava.

---

← [Teste de integração e implementar o método de inserir do repositório](../m28-repositorio-de-video/f338-m28-a03-teste-de-integracao-e-implementar-o-metodo-de.md) · [Validar consistência da entidade retornada do repositório](../m28-repositorio-de-video/f338-m28-a05-validar-consistencia-da-entidade-retornada-do.md) →
