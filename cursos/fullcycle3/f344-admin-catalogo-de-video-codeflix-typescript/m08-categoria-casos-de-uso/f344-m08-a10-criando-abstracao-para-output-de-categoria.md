---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 10
titulo: "Criando abstração para output de Categoria"
duracao: "13:27"
status: transcrita
conteudo_id: 11566
video_id: "6802584c-fdfc-4175-b11d-8cbb76a12e65"
temas: []
---

# Criando abstração para output de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Testes do caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a09-testes-do-caso-de-uso-de-pegar-uma-categoria.md) · [Caso de uso de listagem de categorias](../m08-categoria-casos-de-uso/f344-m08-a11-caso-de-uso-de-listagem-de-categorias.md) →

## Transcrição

**[00:00]** Continuamos a acessar aqui o nosso CodeFlix, nosso admin do catálogo. Agora, vamos pensar numa situação que está acontecendo nos nossos casos de uso, que sempre nos casos de uso que a gente precisa retornar alguma coisa, nós estamos retornando sempre o ID, o nome, a descrição, o executivo e o creator de artes. Está meio que se repetindo. E aqui a gente tem aquela mesma situação lá do mapeamento no repositório dos models e da entidade. Do model para a entidade, da entidade para o model. Essa aplicação sendo muito simples, não tem problema, mas a gente está pensando aqui um pouquinho alto. Então, daqui a pouco, se eu tenho que acrescentar um novo campo, por exemplo, ali na categoria, eu vou ter que sair catando nesses casos de uso a informação que eu quero retornar.

**[00:52]** E a gente está querendo retornar exatamente a mesma informação e retornar exatamente a mesma informação. Então, nós podemos também criar uma camada para poder cuidar desse output, melhorando a nossa manutenção. E num nível mais complexo, essa camada de output também, ela pode ser feita por caso de uso. Então, o caso de uso pode ter ali uma classe, uma estrutura que vai cuidar de como aquilo vai ser retornado também, porque a gente acaba tirando essa responsabilidade do caso de uso. Claro que isso, você tem que saber se vale a pena ou não. O ponto é esse. Mas vamos dar uma olhada aqui no código como que a gente poderia fazer essa situação. A gente tem aqui os nossos casos de uso.

**[01:38]** Inclusive, eu vou fazer uma mudança aqui agora. Eu vou colocar isso aqui sobre use case. Então, a gente vai mover esses testes aqui para dentro. E esses camaradinhas aqui também. Pronto. Então, agora está tudo dentro de use case aqui. Na verdade, era uma pasta que eu já queria ter criado. E dentro de use case, eu vou criar uma pasta common, que vai ser uma pasta... Pode ser shared também, ou common. São coisas comuns aqui a esses casos de uso.

**[02:26]** Inclusive, depois é bom que a gente tem testes que a gente sabe se não teve nenhuma quebra, se o VS Code realmente manteve os caminhos. Mas a gente pode colocar aqui em common algo que vai ser reutilizado entre eles, que vai ser um category output.ts. Então, aqui eu vou criar o tipo de dado, que vai ser o category output. Vai ter o ID, o nome, a descrição. A descrição aqui, a gente pode colocar que ela é um string ou NULL. O isActive, que é um boolean. E o createdAt. Então, isso aqui vai ser usado lá nos três casos de uso que a gente tem no momento, que vão precisar, que é o de criação e atualização, de pegar uma categoria.

**[03:18]** E aí, eu vou criar uma classe que vai ser o category output mapper. Essa classe aqui vai cuidar de fazer o mapeamento para mim. Então, a gente pode colocar aqui um método estático. O compile está dando essa sugestão de DTO, que é o objeto de transferência de dados, que é o objeto burrinho ali, que é só para transferir dados entre camadas. Mas eu vou colocar como output mesmo, que eu acho melhor. Então, a gente recebe aqui a entidade e retorna um category output. Beleza. Então, aqui eu vou retornar todas as informações. Apesar de que a gente pode até simplificar isso aqui. Deixa eu só importar o category aqui.

**[04:05]** O ID. Que vai ser diferente apenas, porque a gente não está retornando ele como category ID, apenas como ID. Também tem a questão do objeto de valor. A gente pode pegar aqui as informações. Então, tem o category ID. E as outras propriedades, a gente pega ali de entity.json. Então, concatena. Isso aqui é apenas para a gente poder reduzir o código. Então, other props. Beleza. Então, feito isso aqui, agora vamos mexer nos casos de uso. Ou até melhor, vamos fazer um testezinho aqui.

**[04:50]** Eu já tenho esse teste só para a gente poder consolidar. Mesmo que seja muito simples, vamos colocar esse cara aqui, o spec.ts. Então, deixa eu só importar novamente. Deixa eu só importar novamente a minha entidade. A gente gera ali uma entidade e vê como ele está fazendo a conversão ali. A gente pode ver também se o método toJson está sendo chamado com o justSpyOn. Porque na hora que eu fizer a chamada... Inclusive, deixa eu mudar isso aqui para entity. Então, nós temos a nossa entidade. Eu estou vendo ali se o toJson vai ser chamado. Então, no momento que eu passar aqui para o meu mapeador, depois eu quero avaliar se ele foi chamado e depois a gente avalia as informações.

**[05:42]** Beleza. Então, vamos começar aqui pelo caso de uso de criação. Então, aqui a gente pode falar que o nosso output... Eu não vou tirar o output, eu vou deixar o output do próprio caso de uso para ele ter o seu próprio output, mas ele vai herdar do category output. Pronto. Como é a mesma coisa, não deu nenhuma diferença. Então, eu vou fazer a mesma coisa para o update. Category output. Aqui ele está dando o erro de import. Vamos fazer os imports de volta. Só para... O VS Code acho que ele não conseguiu... manter as informações, os imports de forma correta.

**[06:33]** Quando a gente move aquela pasta ali, ele tem a interferência, mas não foi. Pronto. Então, restauramos ele aqui e vem o do get também que ele acabou desvirtuando. Então, vou colocar aqui. Not found. E o category também. Do update eu coloquei lá embaixo. Ah, não coloquei, né? Ah, não coloquei sim. Está aqui, o output. Então, aqui do get... Category output.

**[07:22]** Beleza. Então, está reformulado aqui. Agora o que a gente vai voltar neles é justamente para poder usar o nosso mapeador. Então, vai ser o category output mapper.output. Uma outra opção também que a gente pode fazer seria colocar... Isso aqui viraria uma classe e aí o método que o toOutput ficaria dentro também poderia ser uma outra forma de trabalhar, mas isso aqui vai simplificar. Então, a gente vem aqui no get e faz a mesma coisa. Category output mapper.toOutput passando a entidade. E aqui também a mesma coisa.

**[08:11]** Então, category output mapper.toOutput Beleza. Então, vamos rodar aqui os testes de novo. Já deu um monte de zika ali, né? E as zika por conta de import. Vamos ver. Ah, nos testes de integração também ele deu zika, né? Olha só o que aconteceu. Mas pelo menos os testes garantem aqui o nosso funcionamento. Então, vamos fazer os import. Será que quebrou todos? Aparentemente sim, né? Mas não é difícil de recuperar já que a gente tem TypeScript.

**[08:58]** Sem TypeScript isso aqui poderia ser um risco muito grande. Mas os testes até que garantem o nosso funcionamento, né? Porque o teste vai rodar ali, mesmo que não apontou erro, o teste vai apontar de qualquer forma. Então, reinstaurado aqui, aqui também a mesma coisa. Será que... O que ele fez isso? Só moveu um diretório? Não sei porque o VS Code zicou dessa forma. Só moveu a pasta ali, era para ele ter mantido. Então, aqui também a gente importa, importa. E tem mais três ainda para poder importar.

**[09:48]** Pronto. Show de bola. Então, vamos lá. Secolize, aí resta aqui, aqui. E aqui, a gente não pode sair dessa aula sem que os nossos testes estejam passando. Resta o último, que é o da exclusão. A da exclusão eu mexi e... Ele ainda está dando zica? Espera aí. Vou parar tudo isso aqui. O que ele está dando zica aqui? O de criação. Importou errado.

**[10:40]** Tem o update ainda. O update ainda tem. É por isso que é bom mexer com testes, porque a gente sabe que os testes não mudaram. Então, os testes vão garantir que está funcionando. A gente não tem que ficar testando isso na mão. A gente já meio que passou dessa época. A gente tem que ter testes hoje em aplicação. É isso que a gente quer passar aqui no curso para vocês. Tem o caso agora do get. É, o get também. São oito arquivos que eu tenho que mexer. É bom que o VS Code... Normalmente não dá isso, mas ele vai dar isso justamente na aula.

**[11:29]** Está faltando um lugarzinho aqui. Ele importou. Vamos alinhar. Por que ele está cheando aqui comigo? Agora sim. Deixa eu ver se falta... Deve faltar mais um aqui. Por que ele está apontando alguma zica na exclusão? Está falando que o nosso caso de uso... A não ser o caso de uso de exclusão. Teve alguma questão. Chegou a quebrar até aqui.

**[12:18]** Tomara que não tenha quebrado os outros. Se tiver quebrado os outros, aí eu vou pausar o vídeo para poder consertar. E aqui também. Está quebrado. Acredito que seja o último. Vamos lá. A gente tem justamente confiança para poder ficar fazendo isso aqui porque tem teste. Veja que a ideia às vezes pode errar. Se você não tiver teste, imagina como é ruim. Você tem medo. A gente não pode ter medo hoje em dia de refatorar código. Então, pronto. Agora a gente diminuiu os nossos casos de uso.

**[13:05]** Criamos aqui uma nova pasta. E temos essa pasta common aqui. E aí, se você precisar de alguma coisa específica, a gente vai ver isso ainda no curso para output. Nós podemos separar em um arquivo separado. Você pode criar uma pastinha para o seu caso de uso. Tem até um input também separado. Mas maravilha, pessoal. Então, vamos seguindo a nossa saga. É isso aí. E até a próxima.

---

← [Testes do caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a09-testes-do-caso-de-uso-de-pegar-uma-categoria.md) · [Caso de uso de listagem de categorias](../m08-categoria-casos-de-uso/f344-m08-a11-caso-de-uso-de-listagem-de-categorias.md) →
