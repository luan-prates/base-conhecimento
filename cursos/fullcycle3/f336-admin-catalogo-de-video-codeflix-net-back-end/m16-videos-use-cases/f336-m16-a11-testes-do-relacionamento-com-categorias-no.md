---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 11
titulo: "Testes do relacionamento com categorias no useCase CreateVideo"
duracao: "10:11"
status: transcrita
conteudo_id: 9829
video_id: "03f7e161-480a-4624-8604-4846bbbb90aa"
temas: []
---

# Testes do relacionamento com categorias no useCase CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Refactoring to mapping do retorno no CreateVideo](../m16-videos-use-cases/f336-m16-a10-refactoring-to-mapping-do-retorno-no-createvideo.md) · [Implementando o relacionamento com categorias no useCase](../m16-videos-use-cases/f336-m16-a12-implementando-o-relacionamento-com-categorias-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nesta aula aqui, a gente vai partir, continuar o nosso use case ali, né, do Create Video. Porém, nesta aula, a gente vai fazer a questão do relacionamento com categorias, né, no use case. Ok? Então, vamos lá. Vamos puxar aqui. Na verdade, eu vou puxar aqui primeiro, né, o próprio... o gênero, né, o gênero tem um relacionamento com categoria. Então, eu vou puxar o gênero aqui só para a gente ver como que a gente havia feito o use case dele, o Create Gênero. Create Gênero, use case aqui, né. Então, só dar um zoom, né, para ficar melhor para a gente. Ok, acho que está ok. Bom, aqui a gente recebe, né, o Category Repository, para a gente conseguir fazer as consultas. E aqui, a gente verifica, né, se tem categoria.

**[00:46]** Aí, a gente entra no Validate Category, mas isso a gente vai fazer no próximo passo. E aí, para cada categoria, a gente dá um Add Category aqui. E aí, dá um Insert, normal ali. Ok? Então, bom, é isso que a gente vai fazer com o Category primeiro, né. E aí, a gente já vai fazer e implementar, né. Primeiro, a gente vai receber o teste e depois implementar. Então, o que aconteceu aqui? A gente fez aqui, né, um For Each, inserindo os categories aqui. E, então, ao final aqui, a gente deu um Insert, normal. Depois, a gente vai fazer também a questão do Validate, mas o Validate fica para a próxima aula, ok? Então, vamos lá fazer essa questão do Insert, né. Eu posso receber categorias, né, IDs de categorias. E esses IDs de categorias, se receber, eu vou cadastrá-los, ok? Então, vamos lá no nosso teste.

**[01:34]** Nosso teste do vídeo. A gente abre aqui, novamente, o vídeo. Create Video, ok. Na verdade, é no teste, né. Daí, abrindo ali, Unit Test. Application, Vídeo, Create Video. E aí, a gente tem alguns carinhas aqui. E a gente vai pegar o nosso Create Video Test, beleza. Vamos lá aqui pra baixo. Vamos criar um carinha onde a gente passa com categorias, né. Esse aqui é qual? Create Video Throws with Inverted Input. Create Video. Bom, vai ser o Create Video mesmo. Vamos pegar esse cara. E, então, esse cara vai ser, especificamente, né, pra gente testar as categorias.

**[02:19]** Create Video with Categories. Create Video with Categories, IDs. Ok, com IDs de categorias, beleza. Create Video, ok. Vamos só colocar o nomezinho dele certinho. Boa. E na hora que eu vou criar o meu Use Case aqui, Create Video, na verdade, na hora que eu vou criar o input, o input aqui, a gente cria um input com categorias. Aqui, acredito que a gente está usando o input como um record, né. Deixa eu só confirmar. É um record. Então, aqui a gente já coloca as categorias. Vamos ver, né.

**[03:06]** Vai ser uma list? Não, é um enumerable. Pode ser um read-only list também. Read-only collection, na verdade, que é mais genérico. E read-only collection, collection de guides, né, de guides. As categorias, então. Categories, IDs. E aqui ele pode ser nulo, né, eu posso não receber esse cara. E aí o default dele vai ser nulo. Ok. Categories, IDs. E esse cara aqui, eu vou fazer com que ele venha... Na verdade, aqui, né, eu acabei me antecipando. Bom, deixa eu ver esse carinha daqui. Porque, na verdade, aqui eu já estou no input, né. Vamos voltar no teste. E pensar aqui no teste que eu iria passar aqui, né, os meus IDs de categorias.

**[03:55]** Ok. E aí aqui eu iria pegar os IDs de categorias e se veio, né, inserir aqui. Então, vem aqui. E aqui eu espero receber os IDs de categorias, né. Então, vamos lá. Na verdade, eu posso passar um booleão, né. Com categorias ou não. Ou posso receber uma lista aqui de IDs. Vou receber a lista que foi mais fácil lá por fora, né. Então, eu vou fazer aqui que o meu input, ele vai receber, então, um... E... Ah, aqui pode ser uma lista mesmo, né. Uma lista de grid. Grid. Vai ser o... Categories, IDs. E por depois vai ser nulo.

**[04:40]** Acho que ele vai reclamar, né, que eu tenho que falar que esse cara é nulo. Ok, nulo aqui. Deixa eu só quebrar pra ficar mais horizontal. Belezinha. Então, bom, aqui eu posso fazer assim. É, aí depende da formatação que você prefere, né. Pode ser assim ou pode ser assim, né. Tem algumas maneiras. E, bom, aí eu pego esse cara e passo aqui. Que serão os categories, IDs, né. Estou dando aqui quebrando, né, porque de fato ainda não existe esse carinha que recebe os categories, IDs, que é o que a gente vai fazer na próxima parte, que é a parte que a gente vai implementar de fato. Ok, então. Belezinha aqui, né, o test. Eu vou voltar na minha fixture. E aqui, então, eu vou passar os IDs de categorias, né. O que eu farei aqui vai ser vou pegar...

**[05:28]** criar a example categories IDs igual, e aí eu vou chamar o enumerable enumerable ponto range eu vou criar 5 IDs, de 1 a 5 eu vou dar aqui um select na verdade eu não preciso de nada aqui e eu gero um grid aleatório grid ponto new grid ok, eu gero um grid aleatório aqui opa gerando esse grid aleatório eu vou ter aqui 5 grids, venho aqui e coloco nesse cara então, bom, ele vai passar aqui pra dentro, né, já ele está reclamando ah, tem que dar o toList aqui, né toList ok ok, então, gerei 5 5 itens aí grids aleatórios, né, e passei aqui então ele vai criar o input com algumas categorias e aí eu passo o random nele e eu espero que o vídeo ele tenha também e vídeo ponto categories aí aqui eu dou um ponto all eu espero que todos e aí eu passo aqui o categoria id esteja contido nesse cara, exemplo, categoria id exemplo, categoria id

**[07:09]** ponto contents o nosso categoria id, então eu espero que todos estejam contidos, né aqui, perfeito ok certo, então, é isso, cara que eu quero verificar se chamou desse jeito, ah, bom vamos continuar aqui, ok, vou verificar se ele chamou lá com todos, né e o output agora é esperado também que o output traga esse cara, então output ponto choose ponto contents opa na verdade o output na categoria id categoria id ponto choose should be equivalent to e aí tem que ser equivalente ao que?

**[08:13]** ao nosso entendeu? exemplo, categoria id, tem que ser equivalente a esse cara e outra coisinha que eu vou alterar vai ser essa ordem aqui, primeiro eu vou fazer o assert no output, para depois eu fazer a verificação do meu mock, porque eu vou fazer isso? porque o mock se ele der errado aqui ele não vai me dar o detalhe certinho que foi esse id, ele vai apenas falar que não chamou conforme esperado, ele não vai me falar que foi esse id, porém aí eu já vou ter pegado aqui em cima, porque provavelmente ele já não vai trazer os ids aqui e aí ele vai me dar o erro certinho, só para facilitar minha vida em algum eventual troubleshooting aí no futuro beleza? bom, beleza então, vamos ver bom, já vi aqui algumas ids de categorias, né, estou passando esses ids de categorias aqui pra dentro do nosso pra dentro ali do nosso input e aí eu chamo o handle aqui no nosso use case, recebendo ele que já vai ter os ids, eu espero que esses ids sejam passados, sejam retornados no output, porque ele vai cadastrar e aí serão retornados no output também espero que eles estejam na entidade vídeo que vai ser chamada depois do mapeamento ali pra executar, então esse aqui é o nosso teste se eu tentar rodar aqui com certeza ele não está passando, porque não está nem compilando, vamos só tentar rodar aqui só para mostrar ...

**[09:51]** bom, beleza, nem deu ok então, bom na próxima aula a gente parte então pra de fato implementar o use case pra que ele passe os ids ali, tanto pro nosso repositório, como também retorna na resposta, ok? bom, então na próxima aula a gente parte pra essa implementação desse teste aí, brigadão por estar comigo e até a próxima aula, valeu!

---

← [Refactoring to mapping do retorno no CreateVideo](../m16-videos-use-cases/f336-m16-a10-refactoring-to-mapping-do-retorno-no-createvideo.md) · [Implementando o relacionamento com categorias no useCase](../m16-videos-use-cases/f336-m16-a12-implementando-o-relacionamento-com-categorias-no.md) →
