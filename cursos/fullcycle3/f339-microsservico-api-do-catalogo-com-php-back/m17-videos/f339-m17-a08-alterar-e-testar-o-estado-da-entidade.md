---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 8
titulo: "Alterar e testar o estado da entidade"
duracao: "06:35"
status: transcrita
conteudo_id: 11689
video_id: "c630137a-8501-4cd5-9601-7a61c1fdd335"
temas: []
---

# Alterar e testar o estado da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [TDD adicionar objetos de valor a entidade de video](../m17-videos/f339-m17-a07-tdd-adicionar-objetos-de-valor-a-entidade-de-video.md) · [Comecar os casos de uso da entidade de video](../m17-videos/f339-m17-a09-comecar-os-casos-de-uso-da-entidade-de-video.md) →

## Transcrição

**[00:00]** Se a gente olhar para a perspectiva de alterar o estado da entidade, nós temos aqui hoje esses dois booleans, esse Opened e esse Published. O que eu posso ter de opção aqui? Eu posso ter a opção para mudar o status desses carinhas, seja para mudar o status para True ou para False. Então vamos começar pelo teste e validando isso. Vou criar um novo teste, como aqui é o de Shoe, Table, Opened, vou desativar, tanto faz ou não mesmo.

**[00:47]** Então o que a gente tem que fazer? Vou pegar aqui o nosso vídeo, já postamos a perspectiva de primeira, vamos pegar o nosso Opened, se eu não me engano, esse Opened a gente deixou um valor de Full de True, beleza, então vou verificar aqui de novo, Full de True, se eu rodo, normalmente passa, beleza. O que eu vou fazer aqui? A gente vai criar um método lá no nosso vídeo, aí eu vou usar disso, vídeo, Opened ou Closed, ou seja, Toggle, Toggle Opened, mas normalmente esse Toggle não faz tanto sentido, porque quando a gente trabalha com o DDR, a ideia realmente é alterar o estado e deixar bem claro que eu estou alterando o estado dessa entidade, então eu tenho que chamar ele de, esse é um nome legal, Closed, vamos chamar de Opened, não sei se essa palavra existe, mas enfim, ele vai passar o status para Falso, essa é a ideia, beleza, agora tem que ser Falso, eu vou ter um outro método, que passa o estado para True, melhor, o que eu vou fazer

**[02:47]** aqui, esse de abrir eu vou chamar de Closed, para fechar, e esse de abrir eu vou chamar de Opened, simplesmente Opened, beleza, provavelmente vai falhar, porque não tem esse método aqui, vamos criar eles então, vamos criar aqui, vamos abrir Function, temos aqui o nosso método toClosed, para fechar, Closed, no void, aqui eu pego o nosso status Opened, e passo para Falso, e vamos ter o Opened, e pego esse status e passo para True, Opened, maravilha, eu rodo aqui, passo, beleza, para melhorar essa descrição, Opened, Closed, agora a gente faz aquele publish, esse aqui, publish, publish, beleza, a gente pega agora

**[04:40]** o nosso publish, ele tem que ser um valor default falso, que é o valor default dele, que a gente não passou lá em cima, eu vou pegar primeiramente e publicar, publish, aí esse valor tem que ser True, eu publico, e quando eu fizer um unpublish, esse valor tem que ser falso, maravilha, agora vamos criar o nosso publish e unpublish, unpublish, a gente pega o nosso publish e passa para True, e teremos o nosso unpublish, eu pego o valor e passo para Falso, vamos testar esse aqui, alguma coisa errada no unpublish, o método é indefinido, unpublish, ah tá, unpublish, eu coloquei que tem que ser unpublish, agora vamos ver se vai dar certo, opa, testei um só, e tudo passou certinho, então é isso

**[06:34]** aí, e bora continuar.

---

← [TDD adicionar objetos de valor a entidade de video](../m17-videos/f339-m17-a07-tdd-adicionar-objetos-de-valor-a-entidade-de-video.md) · [Comecar os casos de uso da entidade de video](../m17-videos/f339-m17-a09-comecar-os-casos-de-uso-da-entidade-de-video.md) →
