---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 46
titulo: "Testando o caso de exception de not found do video no DeleteVideo"
duracao: "04:10"
status: transcrita
conteudo_id: 9983
video_id: "681a0a33-f93e-4122-8edb-b578f5dc5460"
temas: []
---

# Testando o caso de exception de not found do video no DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a45-implementando-a-limpeza-do-storage-no-use-case.md) · [Testando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a47-testando-o-use-case-createvideo-recebendo-a-media.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula a gente vai dar para o segmento, né? Fazer o último teste aí do nosso delete. Para ele fechar aí certinho. Que vai ser aquele caso de, poxa, e se não achar o vídeo? Tem que dar uma exception e o not found. E essa exception tem que cair aqui por fora, né? No cliente daquela... No cliente daquele use case. Então é isso que a gente vai fazer. Vai ser... Chose, not found exception, not found. Exception, when, video, not found. É isso que eu quero, que ele lance a exception quando o vídeo não for encontrado. Ok. Então não precisa mais daquele vídeo. Também não vou precisar mais passar ID aqui. Esse setup aqui, na verdade, agora eu faço ele lançar, né? Vou dar um chose...

**[00:45]** Chose async. Cadê? Ah, aqui ele deu erro, então acho que ele não está nem reconhecendo, né? Vamos lançar o cara aqui. Esse cara agora pode ser um which is any. Ok. E aqui, agora sim, eu dou um chose async. E aí nesse chose async, o que eu faço, né? New, exception, na verdade not found exception, né? Not found exception. E aí eu quero que ele me return. Opa, e aliás, not found, não. Not found exception, antes sim. Isso. Lá da nossa application. Então isso é vídeo not found. E eu espero que isso caia por fora aqui. Então esse cara aqui agora vai virar uma action. Vai ser var action. E aí eu teço essa action aqui embaixo.

**[01:36]** Action.should.choseAsync. Not found exception. E aí com a mensagem, né? .withMessage. E a mensagem, exatamente a mensagem que veio ali, né? Vídeo not found. E esse cara eu dou um await. Opa. Deu um await porque ele vai ser asyncron. Ok. Então eu preciso que essa exception chegue aqui, né? E eu preciso que ele tenha chamado o repositório aqui. Ele tenha chamado o get. Também preciso que ele não tenha chamado o delete nenhuma vez. Então esse cara aqui vai virar um HXN.

**[02:21]** E eu removo todo esse carinha daqui. E boa, aqui eu posso também fazer isso. Isso aqui vai ficar um pouco maior ali, mas não tem importância. Na verdade vamos fazer certinho aqui, né? Vamos deixar como estava mesmo. E aí agora, na verdade, eu quero que ele nunca tenha chamado esse cara. E aqui também, no unit of work, eu quero que ele nunca tenha chamado o commit. Então eu venho aqui. Logo na sequência commit. Times.never. Nunca tenha chamado o commit no caso de dar um exception, né? Outra coisa também, eu quero que esse storageService aqui também nunca seja chamado.

**[03:09]** Never, ok, já está o never aqui. Então perfeito, né? Eu quero que ele chame o repositório móveis para fazer o get, mas não chame nunca o delete. Não chame nunca o commit e não chame nunca o delete do nosso storage. E que venha um exception para essa mensagem. É isso que eu espero que aconteça. Vamos ver se é o que está de fato acontecendo. Vou dar todos aqui já. E belezinha. É isso mesmo que estava acontecendo. É isso que a gente precisava. Então fechamos aí mais um use case. O delete vídeo já está ok. A gente testou ali o fluxo feliz. A gente testou ali o delete do storage. Se está chamando tudo. Se está chamando o get. Se está chamando o delete do banco. Se está chamando o commit para comentar a organização. Também testamos aí no caso de exception. Essa exception está chegando aqui para o cliente desse use case.

**[03:57]** O cliente do use case é o cara que chamou esse use case. Então a exception está chegando. Belezinha para ele. Então está tudo certo. Mais um use case fechado aí na próxima aula. A gente parte para o próximo. Obrigadão por estar comigo mais uma aula. E até a próxima. Valeu. Abraços.

---

← [Implementando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a45-implementando-a-limpeza-do-storage-no-use-case.md) · [Testando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a47-testando-o-use-case-createvideo-recebendo-a-media.md) →
