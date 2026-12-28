---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado video"
aula: 3
titulo: "Adicionando validações e valores padrão no video"
duracao: "16:04"
status: transcrita
conteudo_id: 12652
video_id: "c4dbefae-37f9-4b16-a028-99b5920233ab"
temas: []
---

# Adicionando validações e valores padrão no video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado video](f334-m19-agregado-video.md)

← [Criando a entidade video](../m19-agregado-video/f334-m19-a02-criando-a-entidade-video.md) · [Criando a interface do gateway de video](../m19-agregado-video/f334-m19-a04-criando-a-interface-do-gateway-de-video.md) →

## Transcrição

**[00:00]** Bom, com a nossa entidade pronta, agora a gente pode já começar a incluir algumas validações aqui. Então, vamos lá. Vamos lá no nosso vídeo. A gente vai criar um método aqui chamado public void validate. Recebendo um validation handler e começaram as validações aqui mas antes de sair codificando as validações a gente deve chamar aqui também o validation handler no validation o que a gente vai querer aqui if id igual a nulo ou id ponto is blank ou is empty vamos no blank handler ponto append always empty né, vamos no blank, handler.append new error id should not be empty, beleza, então em que beleza então é de validado a mesma coisa que agora para o nem nem não é a ito a mesma coisa para o rei tim o rei é obrigatório? Vamos ver aqui no vídeo

**[01:45]** As validações de vídeo Title, description, laudedat e rating O rating é obrigatório sim Description, laudedat E o rating Então são esses três os caras que a gente vai validar também Então Launched at Apesar que ele está comesar que ele tá com um year, beleza, e o rating, então aqui, rating, rating should not be, vou colocar a validação como empty mesmo, não é mesmo que seja nulo, e rating should not be empty também, beleza. esse é o básico acho até na verdade que não tem nenhuma regra de negócio explícita falando isso, mas para um vídeo ficar como Published a gente pode adicionar umas validações extras aqui ó, cadê? Published então, ó, if if published ou melhor vamos fazer uma validação diferente aqui, ó if aqui, então então, if ou vídeo is blank

**[04:10]** opened igual a false open não né published igual a false isso que ele ta recomendando aqui na notificação ah ta is published igual a falso o que ele está recomendando aqui na notícia senhora? ah tá isPublished igual a falso e eu vou até validar antes, primeiro eu valido antes e aí depois eu faço essas verificações aqui e aí pode até dar um return que daí já é indiferente if diferente né, if, if video, if trailer, if, agora trailer, banner, thumb, thumbnail half ou seja se algum desses caras for falso se algum desses caras for nulo a gente não vai avançar, por quê?

**[05:14]** porque pra avançar precisa ter um vídeo precisa ter um trailer pra publicar, precisa ter um vídeo, precisa ter um trailer precisa ter um banner e tem que ter as thumbnails aqui também se não o publish vai ficar sempre como falso, então isso aqui faz parte do nosso domínio, tá bom? Do domínio do catálogo no caso. O que mais aqui, beleza, acho que é isso, só que a gente adicionou de validação, então a gente pode fazer, a gente deve fazer esses testes aqui agora, então vamos lá, o primeiro deles, deixa eu copiar esse aqui ó vídeo when calls video if should distanciate with published should overwrite published to false então a gente vai ter tudo isso aqui Só que o Published A gente vai esperar que ele seja falso Mas a gente vai passar aqui No Published True E O vídeo no caso A gente vai passar uma string vazia E a gente vai verificar que o publisher é o expected publisher é o seguinte

**[07:00]** expected final var actual publisher a gente vai passar como true, mas a gente vai esperar que ele seja falso, então expected published aqui, beleza. Fazer a mesma coisa para o empty banner então expected false banner então expected files ah é imput banner não dá só pra trailer, agora thumbnail, Empty Thumbnail.

**[08:05]** E por último, Empty Thumbnail Holes. Banner, vou deixar isso aqui. Banner, beleza. Então, estamos já verificando aqueles nossos testes, né? Show de bola. show de bola seria interessante também fazer a validação do nulo caso passe nulo que não vai quebrar mas passando o empty também a gente já consegue validar, vai cair lá não vai ficar com coverage 100% das brechas mas vai cair lá a gente até pode fazer o seguinte, daria para utilizar de testes parametrizados aqui, para passar nulo ou vazio e aí fazer essas mudanças é fazer os dois testes com o teste parametrizado se a gente quiser utilizar vou mostrar vamos fazer aqui vai para mim para mim a metade é teste então para a metade do teste ParametrizedTest Então, ParametrizedTest Vamos lá, primeiro por

**[09:48]** Divide, depois a gente faz pros outros Então, givenAvalidVideo GivenAmpedVideo, ó ParametrizedTest Ah, a gente não tá utilizando A gente tem que importar Então depois a gente faz isso Não tem problema Porar, então depois a gente faz isso, não tem problema. Por hora, recomendo copiar e colar para ficar, por hora deixa assim, não tem problema, por hora a gente deixa assim, mas fique sabendo que é interessante fazer a verificação do nulo e do vazio, certo? Senão ele vai dar como uma brecha ali na hora dos ifs e se não tivesse teste e alguém botar nulo, pode ser que aconteça algum null pointer ou alguma coisa do gênero. Enfim, beleza, já estamos validando esse cara, agora vamos validar o restante, né? Então, deixa eu até pegar o teste do gênero aqui. nullcategories, aqui ó, invalid.

**[10:48]** Vamos pegar um desse do invalid e a gente usa ele. given invalid null type ou então null id when calls with then should receive error. Então, tá, vamos trazer tudo isso aqui pra cá, sobrescrever esses casos e o if vai lá. O if vai aqui. A diferença aqui é que a gente vai ter expected published vamos passar um thumbnail ralph aqui, a diferença mesmo é que a gente vai ter o null expected id aqui, é igual a null id should not be empty, beleza, id feito feito vamos fazer agora para o name invalid new name title expected id id utils.unique beleza e aqui é title beleza, title validado agora vamos verificar o rating ou year launch at launch at então var title system design are you nulo year

**[12:46]** então launch that should not be null beleza e agora o último é o rating então null rating a gente vai passar aqui um year now e rating nulo. Show de bola. Então vamos rodar todos os testes aqui e todos os testes estão passando show de bola inclusive a gente deve fazer aquela mesma a mesma lógica aqui ó é vídeo trailer papapá aqui ó categorias diferente de nulo gêneros 2.7.off e aqui cast members diferente de nulo cast members 2.7.off ou seja, só pra não ficar como nulo aqui dentro a gente vai criar um set vazio pra cada um deles pra gente persistir vazio show de bola então vamos rodar aqui todos os testes e é isso inclusive para esse teste do default

**[14:36]** poderíamos ter aqui um carazinho vamos tirar organizar os auto imports. Vamos fazer um teste null collections when called with field should assign empty set e a gente coloca todos aqui como nulls expected, na verdade a gente vai esperar um set vazio e vamos passar nulo nulo, nulo e nulo e aí todos esses aqui a gente vai esperar que seja do tipo string, string, string, beleza, vamos dar todos os testes. Ficou de bola. Então todos os testes do nosso agregado de vídeo estão passando, já estamos validando o básico já estamos usando valores default para algumas coisas, estamos sobrescrevendo o public para falso quando não tiver um banner ou todos os as imagens os resources então está ótimo para a gente continuar até mais

---

← [Criando a entidade video](../m19-agregado-video/f334-m19-a02-criando-a-entidade-video.md) · [Criando a interface do gateway de video](../m19-agregado-video/f334-m19-a04-criando-a-interface-do-gateway-de-video.md) →
