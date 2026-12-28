---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 5
titulo: "Testes do caso de uso de edição de categoria"
duracao: "05:01"
status: transcrita
conteudo_id: 11561
video_id: "6c40973e-be93-4bae-9493-fb7126b27e8b"
temas: []
---

# Testes do caso de uso de edição de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a04-caso-de-uso-de-edicao-de-categoria.md) · [Caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a06-caso-de-uso-de-exclusao-de-categoria.md) →

## Transcrição

**[00:00]** Continuamos a acessar aqui o nosso CodeFlix, nosso admin do catálogo. Agora vamos ver os testes do nosso caso de uso de update, de edição de categoria. A gente vai ver aqui, como nós fizemos lá na de criação, os testes de unidade e também de integração. É a mesma lógica dos testes que a gente já foi vendo aqui no curso e a gente vai discutindo o que é necessário testar. Então, bora lá. Nós temos então um caso de uso, que faz a consulta primeiro da categoria para ver se ela existe ou não, para depois fazer as operações. É chamado método update. E aí, a gente tem a criação. Então, vamos dar uma olhada aqui no teste de unidade.

**[00:46]** Mais uma vez, a gente vai usar o repositório em memória. Então, no before it, eu crio sempre o repositório, zerado, passo para o meu caso de uso como dependência. A primeira coisa é olhar, de fato, se a gente tem um erro sendo lançado. É interessante ver que se eu passar um UUID que não é condizente, inclusive, a gente tem dois cenários. Se eu passar um UUID que não é válido, tem que lançar aquele erro do invalid UUID error. Então, a gente usa aqui o reject, porque sempre a gente está trabalhando com promessa, e não esquecer o await, para ele poder esperar a exceção ser lançada dentro da promessa.

**[01:35]** E tem o cenário, que eu tenho o UUID válido, que aí ele vai retornar o not found. Então, aqui eu já vejo o comportamento no teste de unidade. Por isso que é legal trabalhar com o repositório em memória, porque ele está incorporando todo esse comportamento. Depois que a gente passou por isso, é fazer o update. Então, a gente também vai ver se está chamando o update do repositório, aí eu vou criar uma nova categoria, adicionar no meu repositório, e a gente vai fazendo a variação de input dos dados. Eu até criei um tipo aqui para o meu arranging, a gente vai passar o input, tem que passar o ID com o nome e a descrição. Então, eu quero o mesmo ID de cima, nome e teste, descrição soma description, ela tem que estar ativa, porque ela foi criada de forma ativa e eu não mudei.

**[02:32]** Mas depois, se eu passar um falso, aí tem que mudar para falso. Aí eu não passei de novo, ela tem que continuar falso. Aqui é bom para a gente poder avaliar esse comportamento, porque no update, se eu fizer a passagem de uma informação, sem passar ela, tem que continuar a mesma coisa que era antes. Então, logo aqui abaixo, a gente vai fazendo o expect, também poderia-se usar o test-it se a gente quisesse. Como a gente está trabalhando com essa atualização parcial, tem que ter esse trecho de código aqui envolvido, porque a gente não sabe se vai ter name, se vai ter description, a gente pode passar, então, eu só estou concatenando aqui no execute a informação, se de fato ela está presente no input.

**[03:21]** Então, aquele pattern ali do próprio JavaScript. A gente está usando direto aqui, sem fazer if, o que fica bem simples. Então, se eu tiver name e input, eu vou passar ele. Se eu tiver description e input, eu vou passar ele. Beleza, aí faço ali a sessão. No caso do nosso teste de integração, a gente vai trabalhar com banco de dados. Inicio o SQLite, inicio o repositório, passo o model. Aí a gente pode analisar aqui, como a gente já testou lá no caso de unidade, não precisa ser repetitivo também. Eu quero analisar aqui somente o Not Found, porque a gente já testou lá aquela questão do Invalid UID. Então, aqui eu só quero ver mesmo se vai bater lá no banco de dados, não vai existir, ele vai retornar o Not Found, beleza. Aí o update é a mesma história, a gente passa ali a variação dos dados, você vai ver que é a mesma coisa.

**[04:12]** Inclusive, à medida que você vai evoluindo nos testes, a gente vai ver isso depois, essa parte aqui, se eu não me engano, acho que ela está idêntica à do teste de unidade. A gente poderia abstrair, colocar num arquivo separado, essa sequência de entrada e saída de dados, isso a gente normalmente chama de fixtures, eu coloco num arquivo separado e poderia puxar nos dois. Porque aí, abstraindo, no momento que eu quiser mudar, eu mudo lá, e aí os testes acabam ficando menores e acabam incidindo nos dois lados também. Então, pronto. Já temos aqui o nosso teste de update, deixa eu ver se eu até coloquei o integration aqui em cima, não, está certinho. Então, maravilha pessoal, vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a04-caso-de-uso-de-edicao-de-categoria.md) · [Caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a06-caso-de-uso-de-exclusao-de-categoria.md) →
