---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 43
titulo: "Implementando o fluxo feliz do DeleteVideo"
duracao: "07:13"
status: transcrita
conteudo_id: 9980
video_id: "e4508ca2-fe86-4f52-bcf8-5851311cedca"
temas: []
---

# Implementando o fluxo feliz do DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a42-testando-o-fluxo-feliz-do-deletevideo.md) · [Testando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a44-testando-a-limpeza-do-storage-no-use-case.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui, a gente vai partir, então, pra implementar ali o nosso DeleteVideo, né? O fluxo feliz do DeleteVideo. A gente já fez o teste aqui. Ela não tá rosando aí porque faltam algumas questões. E a gente vai implementar de fato esse cara. Vamos lá. Nosso source. Application. Nossos useCases. A parte do vídeo ali. E a gente vai criar esse cara. A gente já tem o CreateVideo, o UploadVideos e vai ser o DeleteVideo. Esse cara a gente vai colocar aqui, então. Primeiramente, a gente vai criar o nosso...

**[00:46]** Não vai ter output também, esse cara. Então, a gente vai criar primeiramente o nosso input. DeleteVideo. Input. Input, ok. Bom, perfeito. Vamos remover toda essa galera. Aqui, a gente já falou que vai ser um record, ok? Record. Public Record. DeleteVideo Input. E a gente pode entrar aqui e fazer o seguinte. Esse cara, ele vai receber um ID. Que vai ser o Video ID. E é isso, então. Esse cara é isso. Ele vai receber um ID, que vai ser o Video ID. E só isso que ele vai carregar.

**[01:31]** Vamos, então, implementar a nossa interface do render. E deleteVideo. Ok, vou remover toda essa galera. Esse cara, ele vai ser um public também. Public Interface e DeleteVideo. Esse cara aqui, o DeleteVideo, ele vai implementar eRequestHandler. Esse render, ele vai receber o nosso DeleteVideo Input.

**[02:20]** DeleteVideo Input, ok. Ele está reclamando aqui. Type. DeleteVideo, DeleteVideo Input. Cannot be used. Type Parameter Request and Generate. Ah, isso é o verdadeiro, né? Do Request. Request. Vamos voltar lá. Agora acho que vai dar certo. Beleza. Perfeito aqui, então. Não precisa de body nenhum, por enquanto. Na verdade, isso precisava ser futuramente. Mas no momento não precisa. Então, beleza. A gente vem aqui no DeleteVideo. Está certinho também. Vamos criar, então, o nosso DeleteVideo. Vem aqui no Flags.

**[03:06]** Vem aqui nesse cara. E crio o DeleteVideo. Ok. Esse carinha vai ser, então, o nosso public que vai ser o DeleteVideo. Vai herdar do que? Herdar não, né? Na verdade, vai implementar o BigDeleteVideo. E a gente pode implementar a interface aqui. Tem alguns carinhas aí que a gente sabe que a gente vai precisar. Vai ser Private, ReadOnly. Primeiro carinha que a gente vai precisar vai ser o nosso repositório, né? Repositório, né? Então, a interface, né?

**[03:51]** E VideoRepository. A gente pode chamar só de repositório. Repository. Já que a gente não vai precisar dos outros repositórios aqui, né? A gente também vai ter o nosso UnitOfWorks. ReadOnly aqui. UnitOfWorks. E aí vai ser o UnitOfWorks. Ok? Perfeito. Vou vir aqui, então. Vou colocar aqui, TrezeGeralConstrutor. Com os dois carinhas. Perfeito aqui. Deixa eu só tirar esse cara. Bom, show! Então, a gente já tem... Opa! Achei que virou meio louco aqui. Ok. Então, até então... Vou tirar esse cara. E vamos lá. Aqui a gente sabe que vai ser A5, né? A5. Ok.

**[04:37]** A gente sabe que foi com isso. Vamos quebrar isso pra ficar melhor. Só que eu preciso verificar aqui, né? Primeiramente, pegar o vídeo, né? Ver se o vídeo existe. Largo o vídeo. Igual. E aí eu chamo o repositório. Repositório. Get. Passo aqui o nosso ID. Que vai estar ali no input, né? Vou achar uma escada de input. Input. Vir o ID. E... Na sequência, eu coloco também, né? O nosso CancellationToken que a gente recebeu. CancellationToken. Certo. Bom, perfeito. Tendo aqui, então... Ele vai ter dado um Accept se não existir. Então, se ele passou daqui a pouco e existe. Eu só chamo... Repositório.Delete.

**[05:24]** E dou um Delete aqui no nosso cara, né? Repositório.Delete. Vídeo. CancellationToken. Ok. Vai deletar o vídeo. Ah... Não é o vídeo. Ah, tá. Na verdade... É que eu preciso do Await, né? Inclusive aqui também. Await. E aqui também. Await. E aí vai ser... UnitOfWork.Commit. Coloca o CancellationToken, né? CancellationToken. Bom... Então é isso. Aparentemente aqui tudo ok. Ah...

**[06:10]** Preciso retornar, né? Na verdade. Return. Aí vai ser Unit.Value. Isso. Só para dar um return. E perfeito. Beleza. Aqui é para listar tudo ok. Vamos rodar o nosso teste. Ver se realmente está tudo ok aqui. Opa... Algo deu errado. Vamos ver. Tá reclamando que existe? Pode ser ou não? Na verdade eu tinha que ter importado, né? Acabei não importando ali em cima. Mas perfeito. Vamos lá. E boa. Tudo passando ali. Então... Belezinha, né? Na próxima aula a gente parte para trabalhar com o Storage também, né?

**[06:56]** E a gente precisa, claro... Eu vim aqui, né? Eu deletei. Deletei o vídeo da minha persistência. Mas eu preciso também, né? Remover o Storage, né? Remover o que está guardado ali. E é o que a gente vai fazer na próxima aula, beleza? Obrigado por estar comigo mais uma aula. E até a próxima. Valeu, abraço, hein?

---

← [Testando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a42-testando-o-fluxo-feliz-do-deletevideo.md) · [Testando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a44-testando-a-limpeza-do-storage-no-use-case.md) →
