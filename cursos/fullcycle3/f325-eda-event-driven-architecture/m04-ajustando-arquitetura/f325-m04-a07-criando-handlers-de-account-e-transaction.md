---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 7
titulo: "Criando handlers de account e transaction"
duracao: "03:02"
status: transcrita
conteudo_id: 10547
video_id: "b89772b8-8d97-409e-a6d4-7ca63217ada7"
temas: []
---

# Criando handlers de account e transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Criando CreatClient Handler](../m04-ajustando-arquitetura/f325-m04-a06-criando-creatclient-handler.md) · [Implementando webserver](../m04-ajustando-arquitetura/f325-m04-a08-implementando-webserver.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente fez a nossa criação do nosso client, agora a gente tem que fazer a mesma coisa, mas referente a nossa account. Então o que eu vou fazer? Eu vou criar aqui um novo arquivo chamado accounthandler.go, nesse meu accounthandler o que que eu vou fazer? Eu vou criar um type web accounthandler, que vai ser uma struct, que vai receber um create client use case, que vai ser um create account, ponto create account use case, não é create client né, é create account use case.

**[00:53]** Agora, aqui o nosso método construtor, nossa função construtora, pra gente ter o nosso novo objeto, e agora simplesmente a gente vai reproduzir o que a gente já tinha feito antes com o nosso client handler. Então o que eu vou fazer? Eu vou ter um create account, onde eu vou ter o meu DTO, aqui pra mim, olha só, o meu DTO, o copilot que preencheu pra mim tá, vou decodar se não tiver, vou ter um erro, aí eu vou executar, se der erro, eu tenho um erro, aí eu vou retornar o resultado de client created, beleza? E agora por último, eu vou fazer a mesma coisa com a transactionhandler.go aqui pra gente.

**[01:48]** O que esse nosso transactionhandler.go faz? A mesma coisa que esses outros caras fizeram até agora, legal? Então vou criar aqui um type, web transaction handler, que vai ser aqui pra gente um create transaction use case, do tipo create transaction use case. Vou criar a minha função, e agora eu vou criar a minha transação, create transaction, mesmo esquema como a gente fez antes aqui. Recebe o DTO, dá um decode, executa o nosso use case, e faz a criação aqui pro restante, legal?

**[02:38]** Acabou galera, já criamos o nosso transaction, é isso aí. Já criamos tanto o nosso transaction, quanto o account, e também como o do nosso client aqui pra mim. Então tá tudo tranquilo, já criamos essas partes, agora a gente vai ter que fazer algumas configurações do nosso webserver. Até o nosso próximo vídeo.

---

← [Criando CreatClient Handler](../m04-ajustando-arquitetura/f325-m04-a06-criando-creatclient-handler.md) · [Implementando webserver](../m04-ajustando-arquitetura/f325-m04-a08-implementando-webserver.md) →
