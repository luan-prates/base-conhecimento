---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Unity of Work"
aula: 4
titulo: "Redefinindo testes"
duracao: "07:20"
status: transcrita
conteudo_id: 10619
video_id: "3bdc3566-1ab8-46f1-9192-f3e328da6e40"
temas: []
---

# Redefinindo testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Unity of Work](f325-m05-unity-of-work.md)

← [Adicionando UnityOfWork na transação](../m05-unity-of-work/f325-m05-a03-adicionando-unityofwork-na-transacao.md) · [Aplicando Uow nas dependências](../m05-unity-of-work/f325-m05-a05-aplicando-uow-nas-dependencias.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, o que a gente fez? Nós implementamos aqui a utilização de unit of work dentro da nossa transação. Porém, tudo que a gente está fazendo, a gente está usando testes, né? Então, olha só que interessante. Go test, ponto, e agora está quebrando geral. E o porquê que está quebrando geral? Porque a gente mudou realmente a assinatura do nosso teste. Então, agora o que a gente vai fazer? Nós vamos simplesmente chegar aqui nesse nosso create transaction e a gente já vai fazer algumas mudanças. Create transaction test aqui pra gente. Quais vão ser essas mudanças aqui desse cara? Na realidade, o principal ponto que a gente tem que fazer é adicionar o nosso unit of work, legal? E pra fazer essa mudança, a gente vai ter que adicionar um mock do unit of work pra facilitar a nossa vida, legal?

**[01:03]** Então, aqui dentro da pasta de mocks, a gente vai implementar todos os métodos, não tem muito como fazer, não tem muito como coisar, a gente vai implementar todos os métodos do unit of work que a gente precisa pra fazer esse cara funcionar. Como é que vai funcionar então aqui? Vou colocar aqui package mocks, eu vou colocar um type unit of work mock que vai ser uma struct que vai ter o nosso mock ponto, quer dizer, mock ponto mock aqui pra gente, legal? E agora a gente vai ter que implementar aqueles métodos aqui que a gente tem. Se você olhar aqui no unit of work, a gente tem todos esses caras aqui que a gente vai precisar implementar pra ele conseguir fazer parte da nossa interface, vamos dizer assim.

**[01:59]** Então, vamos lá galera! Então, register. Então, eu vou colocar func, func, m, uou, mock, register, recebe o name, uma string, e aqui o repositório. Então, vou colocar fc uou.repositoryFactory pra ele gerar esse cara aqui, e aqui ele só retorna aqui pra mim o que? O m.cold, ela e a scopilot tem hora que atrapalha a gente, né? E o name e o full cycle aqui, o cycle não, o nosso, a nossa factory que a gente tem aqui. Agora o getRepository, vamos ver se ele aprendeu e consegue nos ajudar agora aqui. O getRepository, ele recebe um context.context aqui pra gente, o name, e a gente vai retornar uma interface vazia, né? Pra gente conseguir retornar o que a gente quiser. E agora, a gente recebe aqui, chamou o name, e aqui a gente dá um getError caso ele retorne um erro aqui pra gente. E agora, a gente vai fazer um outro passo nosso, que é com o método do, aqui pra gente, legal? Ou seja, recebe esse cara e faz essa chamada. A gente vai fazer com o rollback, o commit ou o rollback que a

**[03:42]** gente precisa, mesmo esquema. A gente tem que fazer somente com o rollback, agora aqui também. Qual mais? E o unregister, né? Que ele vai fazer essa chamada aqui. Com esses caras aqui, meu povo, a gente consegue utilizar esse cara como mock aqui pra gente, tá? Como que eu faço esse cara ser utilizado no final das contas como mock? Aqui, na hora que eu for trabalhar, eu vou criar um mock.uow 2 pontos igual a mocks.uowMock, aqui pra mim. E agora, o único método que a gente vai precisar, que a gente vai utilizar, é o do, legal? E o do aqui, eu vou colocar assim, o nome do método do, pode passar qualquer coisa, o outro dado também pode ser qualquer coisa, e ele vai retornar new, ou seja, ele não vai dar erro pra gente, tá? É basicamente isso que a gente vai fazer aqui no do. Uma vez que eu tenho esse cara aqui, agora as coisas vão começar a ficar um pouco mais simples aqui pra gente. Por quê? Porque eu não vou precisar dar mais um mock account, e nem no mock transaction, porque eu não vou chamar esses caras mais diretamente, legal? Então, isso aí é um ponto que a gente tem que se ligar. E o nosso createTransactionInput mantém o mesmo, o dispatcher mantém o mesmo, o evento mantém o mesmo, e eu vou precisar de um contexto agora, né?

**[05:26]** Então, contexto.background, e agora, na hora de eu chamar o newTransactionUseCase, eu vou mudar o nosso o nosso cara, né? Eu vou passar, vamos ver como é que tá a ordem aqui, eu vou passar o UnitOfWork, o EventDispatcher e o TransactionCreated. Então, eu vou passar aqui, UnitOfWork, quer dizer, é mock, que a gente vai passar, o dispatch e o event aqui pra mim. E agora, o output aqui pra gente vai ser o quê? OutputError, executar, vou precisar passar o meu contexto aqui pra dentro. E agora, meu povo, o que que a gente vai fazer? Eu não vou ter mais um mock account, nem um mock transaction, e a única coisa, um mock que eu vou ter, é o do meu UnitOfWork. mockUo, assertExpectations, e eu quero ver se o mockUo também chamou o método do, né? AssertNumberOfCalls, o do, e ele chamou uma vez esse do aqui pra gente. Legal? Com isso aqui, em tese, essa parada é pra funcionar aqui os nossos testes. Vamos ver se vai rolar. Passou! Então, quer dizer que nós já estamos, né, meio que resolvidos com esse ponto aqui da nossa transação agora, né?

**[06:58]** A gente está trabalhando com o UnitOfWork e a gente está conseguindo botar as coisas pra rodar. Agora, o que que a gente vai ter que fazer? A gente vai ter que fazer alguns ajustezinhos no createAccount que quebrou, a gente vai ajustar, mas depois disso, a gente vai botar tudo pra rodar. Beleza? Então, vamos nessa!

---

← [Adicionando UnityOfWork na transação](../m05-unity-of-work/f325-m05-a03-adicionando-unityofwork-na-transacao.md) · [Aplicando Uow nas dependências](../m05-unity-of-work/f325-m05-a05-aplicando-uow-nas-dependencias.md) →
