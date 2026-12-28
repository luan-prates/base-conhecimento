---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra - Interface Adapters"
aula: 2
titulo: "Criando a base para os testes do CategoryRepository"
duracao: "15:11"
status: parcial
conteudo_id: 7836
video_id: "b3216339-bcdd-4ee6-a01b-085e79478a26"
temas: []
---

# Criando a base para os testes do CategoryRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra - Interface Adapters](f336-m05-infra-interface-adapters.md)

← [Introdução do capítulo 4](../m05-infra-interface-adapters/f336-m05-a01-introducao-do-capitulo-4.md) · [Criando teste do Insert do repositório CategoryRepository](../m05-infra-interface-adapters/f336-m05-a03-criando-teste-do-insert-do-repositorio.md) →

## Transcrição

> A legenda da plataforma termina em 11:50 de 15:11. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, conforme a gente falou na última aula, que foi a de introdução, nesse capítulo a gente vai atacar a camada de Interface Adapters, né, mais referente à camada de infra, né, a parte de infra dessa camada. Quando eu falo a parte de infra, é a parte dos dados mesmo, né, a parte da... a parte que interfaceia o nosso ORM e o contrato que a gente colocou lá no nosso domênio, né, que é a parte onde a gente, de fato, implementa os repositórios. Então vai ser a parte onde a gente vai estar atacando aí, nesse capítulo, beleza? E bom, a gente vai continuar seguindo com um TDD, porém agora vai ser um TDD um pouco diferente. A gente não vai fazer teste unitário mocando todas as dependências, como a gente fazia nos Views e Pages e na Domain, porque lá fazia bastante sentido. Mas aqui na camada de infra já é algo que não tem tanta inteligência, já é algo que a gente precisa mais verificar se ele está conseguindo fazer a interface legal, se ele está conseguindo servir ali como um gateway certinho, né.

**[00:57]** E para isso é melhor a gente fazer o teste integrado, já realmente chamar o dbContext real, já realmente usar o dbContext ali, já fazer um GET com um dbContext preenchido, de fato, com dados reais ali. Enfim, né, não mocando, porque se a gente mocar é uma camada tão fina, que se a gente mocar, no fim a gente vai estar testando praticamente o nosso próprio mock, né, a gente vai retornar o mock e retornar de volta e não faz muito sentido testar. Então por isso que na parte de infra, bom, claro, né, existem casos e casos, tem gente que às vezes gosta, tem gente que às vezes vê utilidade ali, às vezes dependendo de uma regra muito complexa que você tem, realmente vale a pena você ir lá e fazer um teste unitário também para alguns métodos específicos também, pode ser que valha a pena sim. E também varia um pouco aí, né, de cultura, né, algumas pessoas fazem testes unitários em todas as partes, então também pode ser.

**[01:45]** Mas, pelo menos em grandes projetos que eu passei aí, na grande maioria, esmagadora, a gente não testa unitariamente as questões ali do repositório, a gente testa já integração mesmo, beleza? Então vamos lá, vamos para esse carinha. E bom, a gente, conforme eu falei, vai continuar seguindo aí o TDD, então vamos primeiro criar o nosso teste. E para criar o nosso teste a gente vai criar um carinha novo, a gente não vai misturar aqui o nosso catálogo de unit tests com os testes de integração. Então eu só vou copiar aqui o nome dele para criar um novo. Add, new project, aqui no new project a gente pega XUnitProject, ok. Aqui a gente só muda esse carinha para integration tests. Integration tests, ok.

**[02:30]** Aqui também, ao invés de a gente colocar aqui na raiz, a gente coloca no testes, né, a pastinha vai ser a testes. E ok, é isso. Continuamos aí, seguimos com .NET 6.0, perfeito. Bom, perfeito, eles viram um testezinho aqui que a gente não precisa. Verificar as dependências aqui. A gente já tem o XUnit, já tem o Coverlet, já tem bastante coisinha legal, porém vamos pegar alguns carinhas úteis ali que a gente viu nos testes unitários, né, e aqui vai ser igual também o nosso blocos, é bem útil, então vamos trazer ele aqui. Esse aqui, ok, pode ser a última versão mesmo.

**[03:15]** E outro cara também que faz bastante útil, né, a gente viu aí para dar um pouco de, uma legibilidade melhor, uma expressividade talvez melhor também para o nosso teste, é o nosso Fluent Assertions. Fluent Assertions, ok. Aqui, Fluent Assertions, belezinha. Vamos aqui também pegar ele. Beleza, instalando esses dois carinhas são o que a gente vai precisar aí para os testes. Se aparecer mais alguma dependência, a gente vai instalando no caminho. Bom, a estrutura de pastinhas aqui, a gente não vai testar os testes da nossa Info, dos nossos dados, da implementação dos nossos repositórios. Também vamos testar de maneira, da forma do teste de integração, os nossos Use Cases também.

**[04:02]** Vai ser o próximo passo que a gente vai voltar nos Use Cases e testar novamente, só que agora testar novamente, realmente fazendo integração indo até o banco, ok. Então aqui a gente vai criar primeiro a pastinha que vai ser referente aos nossos repositórios. E aí, na verdade, primeiro eu vou colocar aqui, vai ser a camada, vai ser infra, aí a gente pode colocar .deira, .ef. Aqui eu vou testar a camada de infra. Camada de infra, a parte de deira ali, eu costumo, eu gosto de criar projetos separados, infra .deira, infra .servicebus, infra .eventbus, também infra .serviços de torceiros, eu costumo criar projetos separados.

**[04:48]** Também tem a abordagem de criar um projeto só em infra e colocar tudo ali dentro também, tudo bem. Acho que projetos separados fica mais fácil de você trocar componentes, eu quero trocar alguma coisa, sei lá, eu quero trocar o .entryfirm por .dapper também, forçando um exemplo. Aí eu consigo trocar a .dll ali e tá tranquilo, não preciso trocar os arquivos em uma caixinha e etc. Mas bom, infra .deira .entryframer que é o que a gente vai testar, infra .deira .entryframer, vou esquecer esse carinha. E aqui a gente cria os repositórios. Repositórios. Repositórios, ok. E o nosso primeiro carinha vai ser o repositório da categoria, de fato. Então a gente já cria aqui categoria e repositório. New folder, categoria, repositório, que vai ser o nosso primeiro carinha que a gente vai testar.

**[05:39]** E aí, como o repositório já vai ter vários métodos, a gente não vai acabar não tendo muitos arquivos de teste, igual nos use cases. Cada use case é um carinha individual, independente, então a gente vai acabar testando cada um. O repositório já vai ter um arquivo de teste só, vai fazer vários testes dos vários métodos dele. Beleza? Então vamos lá. Aqui o nosso categoria e repositório. Belezinha. A gente cria o nosso arquivinho de teste. Categoria e repositório. Categoria e repositório de teste. Teste. Ok. E também criamos o nosso categoria e repositório de teste fixer, que a gente vai seguir a mesma abordagem que a gente seguiu nos testes identitários.

**[06:30]** Testes, fixer. Ok. Vamos aqui trabalhar no primeiro da fixer. Vou tirar esse carinha daqui, belezinha. Vai ser public, public, fixer. E a gente segue... Na verdade, aqui também vai ser legal a gente criar a nossa base fixer. Eu vou criar uma faixinha na raiz chamada base, porque é a mesma coisa que a gente fez lá no teste unitário. Base. E aqui a gente vai ter uma base fixer. E por que não referenciar o teste unitário? É porque esses caras têm objetivos diferentes. Então pode ser que a minha classe base aqui no teste de integração possa ter mais do que somente o nosso teste...

**[07:16]** Somente o nosso fixer. Pode ser que talvez... A gente vai vendo aí durante o desenvolvimento, mas talvez o DB.NET caiba em uma classe genérica aqui também. Mas a gente vai entender e descobrir isso mais para frente. Beleza? Então vamos lá. Aqui esse carinha vai ser a nossa base fixer. Base fixer. Belezinha. Esse é um cara public mesmo. Vou deixar esse carinha aqui. Conforme a gente fez no outro, ele vai ter um protected. Protected. Faker. Vai ser o nosso faker mesmo.

**[08:01]** Faker. GetSet. Ok. Deixa eu só pegar aqui o faker do nosso bogus. Ok. Using bogus. Beleza. Aqui ele está retomado, porque é non-nullable. E eu não coloquei no constructor. Vamos fazer isso agora. Constructor. Bom, pode receber o faker sim. Mas a gente vai tirar ele aqui. Não vou reescrever esse não. E aqui por enquanto só tem um faker. Vou deixar só. New. Faker. Opa. New faker. E aí a gente coloca ele como pt-underline-br.

**[08:48]** pt-underline-br. Perfeito. Então a nossa base fixer está aqui. Então agora aqui na nossa testfixer a gente erra da base fixer. Base fixer. Ok. E também a gente faz conforme a gente fez no site do editor. Então a gente precisa daquela collection também. Então a gente vai ter que ter um category repository testfixer. Collection. Public class. Ok. Esse cara vai errar do i. Fixer.

**[09:35]** Collection. E aí vai ser uma coleção desse carinha aqui. Beleza. Vamos tentar puxar aqui o document. Na verdade novamente eu coloquei invertido. Aí collection fixer. Beleza. Bom, esse carinha aqui está reclamando. Already contains definition for category repository testfixer. Ah, é verdade. Esqueci de chamar de collection esse cara. Collection. E aqui a gente coloca que é uma definição de collection. Então collection definition. Name of. E a nossa fixer.

**[10:26]** Perfeito. Bom, nosso próximo passo então é a gente ir no nosso teste e injetar a nossa category repository testfixer. A base fixer a gente ergou lá já. Public esse carinha. Esse carinha aqui a gente tira. Public class. Category repository testfixer. E aqui a gente coloca qual que é a collection que ele vai receber. Collection. Opa. E bom, vai ser name of. A nossa fixer. E aqui a gente importa o exigent. Então, belezinha né.

**[11:12]** Só dar uma buildada geral aqui para ver se está tudo certinho. E bom, pelo menos o esqueleto é do nosso teste. Vocês percebem que vai ser bem semelhante ao que a gente fez ali nos use cases. Porém, agora vai ser um teste de integração. Então, a gente vai criar um banco de memória. Não vamos mocar né. A gente realmente vai injetar a library context. E na próxima aula a gente começa a escrever os nossos testes aí né. Não vou começar a escrever já para também não prolongar muito essa aula. A gente já está passando um pouquinho dos 10 minutos. Então, na próxima aula a gente foca na escrita dos testes. Ok. Bom, espero que você tenha gostado aí. E até a próxima aula. Abração hein.

---

← [Introdução do capítulo 4](../m05-infra-interface-adapters/f336-m05-a01-introducao-do-capitulo-4.md) · [Criando teste do Insert do repositório CategoryRepository](../m05-infra-interface-adapters/f336-m05-a03-criando-teste-do-insert-do-repositorio.md) →
