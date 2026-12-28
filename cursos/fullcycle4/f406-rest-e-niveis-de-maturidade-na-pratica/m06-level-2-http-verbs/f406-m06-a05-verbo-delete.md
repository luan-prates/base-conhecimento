---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 5
titulo: "Verbo DELETE"
duracao: "08:14"
status: transcrita
conteudo_id: 14797
video_id: "9adcb2a8-f746-47ad-8579-fa05e5996c44"
temas: []
---

# Verbo DELETE

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Verbo PUT e PATCH](../m06-level-2-http-verbs/f406-m06-a04-verbo-put-e-patch.md) · [Aplicação do conceito de stateless na API](../m06-level-2-http-verbs/f406-m06-a06-aplicacao-do-conceito-de-stateless-na-api.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui no nosso curso de REST, agora nós vamos implementar o verbo delete e é legal o que aconteceu na nossa API na especificação do HTTP desde lá do começo dos anos 2000. Então, ele serve justamente para a gente poder descrever essas operações que são muito comuns. aqui, por exemplo, a exclusão de um customer ali na área administrativa, e tirar esse sufixo daqui e usar apenas delete.

**[00:53]** A mesma coisa para a categoria, então aqui... E nós temos o último, que é o de produto. Pronto. Tem mais um caso que é em relação ao carrinho, né, porque nós podemos remover um item passando o id, né, vamos sempre lembrar, nos guiar em relação aos tipos dos verbos aqui. Porque o delete é idpotente e não seguro. Ou seja, ele vai alterar o estado no servidor, mas se eu chamar ele várias vezes ali, ele não vai modificar o estado.

**[01:40]** Então, se eu tentar remover o item ali com id, lembra daquela história que eu falei de remover o último, remover o primeiro, aí você está desvirtuando o objetivo, a semântica do verbo? Aqui não tem problema nenhum, aí fica até mais fácil. Então, modificamos tudo que tinha. O clear aqui não é excluir, eu não estou removendo esse recurso da minha máquina de estados. Estou apenas limpando o carrinho, mas ele existe ainda. Então, aqui não poderia ser um delete, né? Ficaria estranho. Lembre-se da carga do post que pode ser usado para várias situações. Então, nós vamos chegar aqui no admin do customer, aí na parte da exclusão que está aqui por último, ou quase por último, né? Só mudar o express support isso aqui e tira essa parte. Aí faço a mesma coisa para produto.

**[02:43]** Aqui é o nosso CSV, aqui, então tiro aqui, coloco para cá, aí faltou o da categoria. Esse é bem simples, né? Pronto. E agora, o cart por último. Então, na hora que a gente vai remover aqui um item, tem esse remove mais, tem só um delete. Pronto. Então, vamos fazer um teste para ver se tudo funcionou e depois nós vamos falar mais algumas coisas sobre esse web. Então, primeiro, vou cadastrar aqui um customer, obviamente depois eu vou rodar a minha API, né, que eu esqueci de fazer isso aqui.

**[03:31]** Então, vamos criar um customer, e agora nós vamos fazer a exclusão. Olha como é que fica legal, né? E, ah, fiz o login, né, Não posso fazer a exclusão sem fazer o login. E até mesmo tem uma coisa que... Como é que eu consegui fazer a criação? Ah, a criação está aberta. Eu tinha pensado que a nossa API estava com alguma falha de segurança. Então, eu vou criar aqui uma categoria, excluir uma categoria. Aí eu vou criar um produto, excluir um produto. Agora a gente bate o olho ali e já vê o delete, né? Agora eu vou criar um produto novamente para poder testar o carrinho.

**[04:23]** O nosso carrinho que usa cookies até o momento, então vamos fazer essa chamada aqui, aí nós vamos passar o cookie para cá. Temos removido com sucesso, então se eu passar o cookie de volta, tá aí, meu carrinho vazio, show de bola. Então, nós conseguimos fazer a implementação, e aqui eu lembro daquela situação envolvendo a exclusão, porque às vezes eu posso, na verdade, qualquer operação eu posso fazer ela em cima da coleção de recursos, né. em cima da coleção de recursos. Eu posso querer criar vários produtos ao mesmo tempo, várias categorias, isso está completamente dentro do REST.

**[05:14]** Mas no caso da exclusão é algo muito comum. A gente quer excluir vários ao mesmo tempo. O verbo delete tem a mesma restrição no protocolo HTTP que o get. Ele não aceita BORI. Ele não aceita BORRY. Ele não aceita BORRY. Então, uma opção de fazer a exclusão de vários produtos, por exemplo, seria justamente passando aqui os IDs. Muitos APIs são feitos dessa forma aqui e às vezes se eu tiver outro critério, na verdade é separado por vírgula, desse jeito aqui. Se eu tiver outro critério, na verdade é separado por vírgula, desse jeito aqui, se eu tiver outro critério eu acabo passando aqui como vários parâmetros de carryparameters, mas as vezes isso aqui pode ficar estranho, a URL pode ficar grande e nós temos uma restrição no número de dados que é possível passar na URL. Às vezes pode não ser conveniente.

**[06:06]** Então, nós podemos fazer justamente um barra products usando uma anotação barra delete, barra underscore delete ou só delete, enfim. Aí eu poderia passar um como vários aqui, isso está dentro também. O REST, ele tem uma gramática variada para que a gente possa combinar com os recursos, a ideia é justamente essa, mas tem a sua devida limitação também, a gente não vai ter todas as resoluções para todos os problemas, o que a gente não pode fazer, por exemplo, é jogar aqui algo de um get para poder fazer uma exclusão.

**[06:53]** Agora, pessoal, vamos dar uma olhadinha aqui no nosso readme que eu fiz as modificações atualizando a tabela como que ficou, porque nós já fizemos aqui a implementação dos verbos principais, os que são usados normalmente para poder fazer um CRUD. Então, olha só como que ficou agora. Nós temos uma diversidade de verbos maior, post, get, patch, delete, e uma padronização nos resources. Não temos mais aquele barra qualquer coisa. A gente sempre vai entender o que está acontecendo ali, combinando o verbo com o recurso. Mudou o verbo, muda a representação que eu vou fazer com o recurso.

**[07:48]** Então, essa aqui é a beleza mais básica que a gente tem em cima do REST. Então, chegando a esse ponto do verbo aqui, nós quase chegamos ao ápice do nível 2. Mas ainda nós temos que fazer, agora com os verbos, exige que eu trabalhe bem com outras coisas e nós vamos terminar isso nas próximas aulas. Então é isso aí e até a próxima.

---

← [Verbo PUT e PATCH](../m06-level-2-http-verbs/f406-m06-a04-verbo-put-e-patch.md) · [Aplicação do conceito de stateless na API](../m06-level-2-http-verbs/f406-m06-a06-aplicacao-do-conceito-de-stateless-na-api.md) →
