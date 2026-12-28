---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 21
titulo: "Criando helper de teste para iniciar um app Nest"
duracao: "06:54"
status: transcrita
conteudo_id: 11761
video_id: "5692dd20-4da0-44df-b9f7-da0c5dc9200f"
temas: []
---

# Criando helper de teste para iniciar um app Nest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Iniciando testes end to end](../m11-api-rest-de-categoria/f344-m11-a20-iniciando-testes-end-to-end.md) · [Criando end to end para criação de categorias](../m11-api-rest-de-categoria/f344-m11-a22-criando-end-to-end-para-criacao-de-categorias.md) →

## Transcrição

**[00:00]** Salve, DAS. Beleza? Continuando a nossa saga aqui no nosso CodeFix, assistindo o catálogo. Na última aula, nós tivemos ali a nossa primeira experiência com os testes end-to-end. A gente viu que nem tudo é tão direto quanto parece. Aquele exemplo básico ali do NEST-JS serviu como base, mas ele não atendeu às nossas necessidades, porque a gente teve que pegar aquelas configurações globais de interceptor, de filter, de pipe, e jogar em um outro arquivo, criando uma função para poder aplicar em cima de uma instância de um app do NEST-JS. A gente usou essa função tanto no main quanto ali no teste. E se a gente continuar trabalhando ali daquela forma, vai ficar muito repetitivo os códigos do end-to-end e não vai ficar fácil de manutenção.

**[00:50]** Então, nessa aula, nós vamos criar um helper para poder nos ajudar a sempre criar ali a instância da aplicação conforme a gente precisa. Então, bora lá no VSCode. A gente pode criar isso aqui no Shared, com a pastinha Testing, e eu posso criar uma pasta de Helpers. Então, nós vamos ter aqui um bom nome, que seria um StartApp. Então, aqui a gente vai pegar esse trecho de código. Vamos mandar para cá. Claro que aqui não vai ter essa parte de categoria, então, tira isso aqui fora, tira isso aqui fora, importa NEST-Application, teste-módulo e teste.

**[01:44]** Aqui, eu já quero importar o app-módulo. Então, compilei o meu módulo, iniciei a minha aplicação e apliquei a minha configuração, que eu tenho que importar também, e fiz o init, beleza. Outra coisa que eu posso fazer, na verdade, eu posso fazer, é jogar um app close, porque a cada teste é importante que a gente feche a nossa instância de aplicação, para poder evitar, principalmente, problemas de memory leak, porque aí eu vou pedindo memória, ele vai criando a aplicação, não vou fechando as coisas, depois, a gente perde esse uso de memória, não tem como devolver mais, pronto, os testes vão crachar e tudo mais.

**[02:34]** Aqui, eu tenho que tomar cuidado com uma coisa, porque pode acontecer que no before it, ele não consiga criar a instância da aplicação por algum motivo, vamos supor que o módulo aqui não compilou certinho e tal, então, isso aqui não executou corretamente, e aí, ele acaba indo para o after it, a gente tenta executar algo com o app que é undefined, então, a gente vai usar o optional chaining do JavaScript, para que ele faça a verificação, se for undefined, ele não vai executar esse close aqui, a gente não vai ficar tendo um erro que vai ficar encucando a nossa cabeça. Beleza. Agora, vamos pensar aqui no uso desse camaradinha, porque a gente vai acabar abstraindo essa partezinha toda aqui, então, vamos colocar que eu vou chamar o start app aqui, e eu precisaria, de alguma forma, da instância do app, para poder capturar serviços e outras coisas também, seria muito importante.

**[03:45]** Mas, aqui, eu não posso retornar o app, porque ele só vai ser concebido nos hooks do Jest. Então, a gente pode usar aquela mesma estratégia, lembra lá do helper do SQLite? Como que a gente fez? Foi... Eu não lembro o nome dele. Vou tentar pesquisar aqui. Eu vou achar, vai estar por aqui. Testing. É helpers mesmo. A gente fez aquela estratégia de ter aqui um ingestion, então, a gente pode usar a mesma estratégia para poder pegar a instância que está ali como privada, conceitualmente privada.

**[04:33]** Então, aqui, eu vou mudar esse carinha para... descore app, e aí, o retorno aqui, ingestion app, retornando o nosso app privado. Agora, aqui vai ficar bem melhor, porque eu posso pegar o app aqui conforme eu quiser. Posso chamar ele de app helper, por exemplo. Então, aqui, essa parte eu não preciso, não preciso, não preciso, não preciso. Aí, aqui, vai ser app helper.app.

**[05:24]** Pronto. Vamos ver se vai dar certo. Aqui, também, eu preciso chamar o app helper.app, né? Pronto. Recuperamos o teste. Essa partezinha não precisa mais. O nosso teste fica bem menor. E, agora, vai ficar mais fácil para a gente poder trabalhar, né? E, aqui, como a gente está usando o teste it, se bem que eu poderia colocar... Por enquanto, eu vou deixar esse start app aqui em cima. Se, por alguma necessidade, algum outro teste que a gente for fazer aqui tiver uma diferença, a gente passa, usa ele diretamente dentro de cada describe, dentro de cada it aqui, mas, por enquanto, eu vou deixar esse cara aqui.

**[06:23]** Ele está dando um erro ali, porque eu não estou usando a minha categoria. Mas, está certinho agora, né? Então, é o que eu já expliquei para vocês. Abuse e lambuze de helpers, porque a gente precisa tornar os nossos testes cada vez mais simples. Não precisa me preocupar aqui, ficar importando e lembrando daquelas etapas de criar sempre um mod, criar a aplicação. Deixa isso para um helper. Maravilha, pessoal. Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Iniciando testes end to end](../m11-api-rest-de-categoria/f344-m11-a20-iniciando-testes-end-to-end.md) · [Criando end to end para criação de categorias](../m11-api-rest-de-categoria/f344-m11-a22-criando-end-to-end-para-criacao-de-categorias.md) →
