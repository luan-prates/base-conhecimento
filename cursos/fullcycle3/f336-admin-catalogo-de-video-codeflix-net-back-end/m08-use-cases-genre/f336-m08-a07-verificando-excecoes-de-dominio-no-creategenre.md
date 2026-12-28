---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 7
titulo: "Verificando exceções de domínio no CreateGenre"
duracao: "12:33"
status: transcrita
conteudo_id: 8296
video_id: "bfb7dea6-59c9-4e21-b7a4-d2601e845054"
temas: []
---

# Verificando exceções de domínio no CreateGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Refactoring da verificação dos IDs](../m08-use-cases-genre/f336-m08-a06-refactoring-da-verificacao-dos-ids.md) · [Primeiro teste do use case UpdateGenre](../m08-use-cases-genre/f336-m08-a08-primeiro-teste-do-use-case-updategenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui, a gente vai dar para o segmento os nossos testes do CREATE GENERA. E dessa vez a gente vai testar aquela questão da validação do domínio, né? A gente não pode ter um nome que seja vazio ou nu, não é? Vamos só puxar aqui no nosso domínio novamente. Na verdade, no domínio, né? A gente criou ali a validação da entidade de GENERA, né? A validação que a gente trabalha é, não pode ser um nome vazio ou nu. Então é isso aí que a gente vai trabalhar agora, né? Que a gente vai fazer. Então vamos lá. Eu vou tentar criar um carinha que seja nu aqui. Vamos lá.

**[00:46]** Vou lá nos meus testes, né? UNIT TESTES, aqui no nosso APPLICATION, GENERA, CREATE GENERA. E vamos lá, CREATE GENERA aqui, ok? Certinho. Bom, eu vou fazer exatamente igual a esse TROLL porque ele vai ser bem parecido. Vamos copiar aqui. Vai ser um TROLL também. Então o que eu vou fazer aqui vai ser CREATE GENERA. Na verdade, como eu estou no CREATE GENERA, né? Eu vou postar somente TROLL WHEN NAME IS INVALID. E eu vou chamar esse cara aqui.

**[01:34]** E aqui, na verdade o DISPLAY NAME vai ser... Na verdade o DISPLAY NAME vai ser o DISPLAY NAME mesmo, né? Mas aqui vai ser um THEORY esse cara porque eu quero passar alguns valores. E aqui eu vou dar um STRING NAME, ok? E eu vou dar alguns INLINE DEIRAS aqui. INLINE DEIRA, primeiro, VAZIO, é inválido, né? Segundo, NULL, é inválido. NULL, é inválido também, ok? Terceiro, ESPAÇO VAZIO, é inválido. Ok, esses três carinhas aí que eu quero passar. Ele está reclamando aqui, né? REMOVER, é, porque não foi usado ainda. De fato, não foi. Aqui no nosso INPUT tem o GET EXEMPLAR INPUT que vai ficar pegado. Na verdade a gente vai pegar só um GET EXEMPLAR INPUT agora.

**[02:21]** GET EXEMPLAR INPUT. Ok. E aqui também eu vou fazer com que ele passe o NAME também. Quando a gente já quiser preencher ele com o NAME ali. Então eu vou dar um F12 aqui. Ok. Bom, GET EXEMPLAR INPUT e digamos que eu passe um NAME aqui. NAME. STRING NAME. Ele pode ser NULLABLE. E por DEFAULT, vem NULL. Ok. Agora eu vou ter que criar um corpo aqui. Na verdade não preciso, né? Vai ser NAME ou, se for NULL, vai acabar pegando o GET. VEG GENERAL NAME.

**[03:06]** Beleza. Bom, ok. Então é só eu passar o NAME ali. Deixa eu ir lá no nosso carinha, no nosso teste. Então agora eu posso passar o NAME aqui. NAME. Ele vai criar. É um DIT SHOW com esse INPUT. Perfeito, então. Aí tudo aqui segue. O EXEMPLAR GUIDE. Na verdade não preciso do GUIDE mais porque eu não vou testar categorias. GENERAL REPOSITORY. CATEGORY REPOSITORY. UNIT OF WORK. A gente precisa desses carinhas. Só não preciso desse SETUP porque nem vai entrar. Eu não vou passar nenhuma categoria. Então nem vai entrar ali. O USER CASE é esse mesmo. Porque eu quero testar esse mesmo. Só vai mudar aqui, que na verdade eu quero que ele dê a EXCEPTION de INVALID ENTITY EXCEPTION. É isso?

**[03:52]** Na verdade não. Deixa eu só pegar o nome certinho aqui. Tá no nosso DOMAIN. EXCEPTIONS. ENTITY VALIDATION EXCEPTION. É, foi quase. Vamos lá então. ENTITY VALIDATION EXCEPTION. Ok. Vamos trazer lá do nosso DOMAIN. Beleza. E aqui o que ele vai trazer é o nome do campo, que é NAME. NAME SHOULD NOT BE NULL OR EMPTY. Ok, bom, se eu não me engano é esse mesmo o erro que ele traz. E aqui eu vou verificar se chamou. Na verdade eu não preciso verificar se chamou esse cara não. A única coisa que eu preciso verificar mesmo é se deu essa EXCEPTION e se é isso mesmo que ele trouxe. Vamos testar.

**[04:37]** Teste o EXPLORER. Agora a gente tem vários carinhas aqui. Eu vou testar. Vamos lá. RUN. Opa, deu ruim aqui. A mensagem da EXCEPTION esperada é essa, né? Mas a que veio foi NAME SHOULD NOT BE EMPTY OR NULL. Ok, eu tenho que inverter e tirar essas aspas que eu coloquei ali, né? Perfeito. Então, vou tirar essas aspas aqui que não tem. NAME SHOULD NOT BE EMPTY OR NULL. Ok, em TED agora está certinho. Vamos lá. RUN.

**[05:26]** Ok, passou, passou, só não passou no NULL. Vamos ver. É desesperado, né? Uma Entity Validation Exception, mas não jogou a EXCEPTION. E aí? Não jogou a EXCEPTION? Como assim, né? Porque, poxa, se eu passar um NAME NULL, como que ele não jogou a EXCEPTION? Vamos descobrir já. O nosso INPUT aqui... Ah, verdade, verdade, né? É que se eu passo NULL, ele acaba pegando o default, né? E aí realmente não vai dar certo. Vamos pensar aqui de uma maneira, quando for NULL... Na verdade, vou acabar tendo que jogar o NULL mesmo. E... Vamos ver, quando não for então... Vamos lá, vamos ver esse carinha. GET EXIMPLE INPUT. Agora a gente vai mudar esse carinha aqui pra ficar mais fácil.

**[06:12]** GET EXIMPLE INPUT vai se manter como era. Vamos voltar aqui. GET EXIMPLE INPUT se mantém como era. E a gente criou uma sobrecarga aqui pra ele. O GET EXIMPLE INPUT que recebe NAME. E esse NAME não vai ser opcional, não. Agora vai ter que criar um NAME. Só que ele vai poder ser NULL também. Ok? E agora a gente vai passar aqui o que vier. Ok? GET EXIMPLE INPUT. Só que agora a gente tem uma sobrecarga, né? Não é mais o valor default. Então, se eu passo algum valor, ele já vai usar esse segundo aqui. É que ele tá reclamando, mas eu vou só pra forçar... Falar que eu garanti. Mas na verdade eu não tô garantindo, inclusive eu tô passando NULL, né?

**[06:57]** Então vamos dar, vamos ver novamente aqui. Ver se sai esse carinha. RUN. Acabou sendo um falso negativo. Foi um negativo por causa do teste, né? Mas agora, tudo belezinha. Tudo passando. Inclusive, quando qualquer um desses valores está dando o EXCEPTION que a gente espera. Então, perfeito. E um ponto aí que eu acho que vocês já perceberam, é que tá quebrando, né? Se eu rodar aqui, se eu der um rebuild geral... Não tava quebrando os testes, porque a gente tava rodando somente ali, puxando da DOMAIN e da APPLICATION, né? Mas se eu rodo esse carinha, você vê aqui que é... Category does not implement, né? Por quê que não implementa? Porque eu acho que ele é um carinha novo, né? Que é aquela chacarinha pra ID's. Eu vou colocar um cara aqui que eu ainda não vou testar. Mas também eu vou dar só um THROW EXCEPTION aqui. Esse carinha aqui.

**[07:42]** Que é o nosso GET ID's list by ID's. Na hora que a gente chegar na parte livre, a gente testa ele. Mas é apenas pra gente não ficar tendo... Tendo erros aí, né? Tendo erros no console toda hora. Vou só fazer isso aqui. Belezinha. Ok. Na verdade é melhor quebrar aqui. Beleza. Então agora a gente já consegue buildar ele novamente. Depois a gente vem aqui. Daqui a pouco a gente entra na parte da infra e implementa esse carinha. Aí vai ser bem legal. Mas por enquanto a gente deixa ele aqui no NONTHROWL, só porque a gente precisa implementar a interface. Então tá tudo passando. Inclusive a gente consegue já rodar aqui... O nosso teste indiferente eu não vou rodar. Porque eu não tô com o container rodando e também não precisa. Mas eu vou rodar os nossos testes de integração e os nossos testes unitários.

**[08:27]** Só pra garantir que tá tudo ok. Nesses carinhas, ok? Vamos só deixar ele rodar. E aí agora que a gente ajustou também pra gente conseguir buildar o projeto certinho. Vamos lá... Bom, perfeito. Já rodou até. Tudo rodando belezinha, tudo verdinho. Beleza. Então, tudo certo. A gente fez aí a nossa validação também do erro que veio do domínio, né? Esse aqui nem precisou implementar porque já tá implementado lá no nosso aggregate, né? Nossa agregação, entidade raiz de agregação do General. A gente só precisou verificar se ele realmente tá deixando a exception sair pra cá.

**[09:13]** Tá bom. O nosso Create General, de maneira geral, tá ok, tá pronto aí. Vamos só pegar ele aqui. Use Cases, General, Create General, Create General. Então, bom, a gente pega aí por dependência, né? Repositório de categoria, repositório de gêneros, o Unit of Work. E aqui, na sequência, a gente instancia o General, verifica se tem ID de categorias. Se deu ID de categorias, a gente dá um validate nessa galera. Inclusive, vamos só ver aqui. A gente pode fazer aqui também, né? Mas aqui no validar, eu posso checar. Na verdade, não precisa ir no banco. Se existe algo, mas está vazio ali.

**[09:59]** Então, ID's in persistence, eu posso fazer isso somente se ele tiver realmente algo. Se ele tiver algum item cadastrado. Vamos só ver aqui. Eu poderia fazer isso aqui também, né? If CategoriesIDs.counts ou 0, né? Maior que 0. O que ele vai fazer? Na verdade, deixa eu só fazer isso aqui. Bom, aqui ele vai verificar, ele vai usar o Optional Chain aqui.

**[10:49]** Se não for NULL, ele vai pegar o COUNT, né? E se isso aqui for NULL, ele retorna ID NULL. Mas então, eu uso aqui o nosso NULL Coefficient, né? Que se for NULL o lado daqui, ele vai pegar o 0. Ele vai acabar sendo 0, ok? Ou mesmo se o COUNT for 0, né? Porque não tem item. Então, eu faço isso aqui só para facilitar um pouco aí, para ficar melhor. E assim, eu tenho certeza que os carinhas de baixo, eles já vão executar somente se COUNT tiver... Se a nossa lista tem ID, né? E se não for NULL. Porque na verdade, como estava antes, essa lista bem vazia, ele vai acabar chamando esses carinhas aqui. E vai acabar chamando o banco para uma lista vazia, né? Então, não faz muito sentido. E aqui eu posso colocar SIM, porque ele vai executar o FOR IT, somente se esses carinhas não forem NULL.

**[11:37]** Se esses carinhas forem NULL, ele nem executa. E aí, está tranquilo. Ok? E aí, o ValidateCategory só vai executar também se esse carinha for chegar em algum item cadastrado. Não apenas não ser NULL. Não ser NULL e tiver algum item cadastrado. Ok? Bom, feito esse REFECTOR aí, vamos só garantir que está tudo redondo ainda. Vou pegar esses dois caras aqui. Na verdade, a gente não precisa pegar esses dois caras não, né? Eu vou pegar somente o CREATE GENERAL aqui. CREATE GENERAL, esses carinhas aqui. Vamos executar. Beleza. Tudo passou. Continua tudo ok. Ó, tudo passando. Belezinha. Então, é isso. Finalizamos aí... Perdão. Finalizamos aí o nosso CREATE GENERAL. A gente fez todos os testes. Tudo bonitinho.

**[12:22]** Beleza? Então, agora a gente partir para o nosso próximo Use Case na próxima aula. Beleza? Bom, muito obrigado por estar comigo mais nesta aula. E até a próxima, hein? Abração. Valeu.

---

← [Refactoring da verificação dos IDs](../m08-use-cases-genre/f336-m08-a06-refactoring-da-verificacao-dos-ids.md) · [Primeiro teste do use case UpdateGenre](../m08-use-cases-genre/f336-m08-a08-primeiro-teste-do-use-case-updategenre.md) →
