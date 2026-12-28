---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 52
titulo: "Setup para os testes do use case GetVideo"
duracao: "05:36"
status: transcrita
conteudo_id: 10082
video_id: "d89b0a57-dddd-4a3b-9063-1e5754e80151"
temas: []
---

# Setup para os testes do use case GetVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a limpeza do storage de videos no use case CreateVideo](../m16-videos-use-cases/f336-m16-a51-implementando-a-limpeza-do-storage-de-videos-no.md) · [Testando o caminho feliz do GetVideo](../m16-videos-use-cases/f336-m16-a53-testando-o-caminho-feliz-do-getvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, na última aula a gente fechou, né, deu o nosso Create Video também recebendo as mídias. Então, agora a gente vai para o nosso próximo Use Cases. A gente vê aqui, a gente já... Cadê os nossos... Opa! Na verdade, aqui no Application, Use Cases, né, referente à nossa agregação de vídeo, a gente já tem o nosso Create, nosso Delete e o nosso Upload Mídias, né? E a gente tem alguns carenças ainda que faltam, né? Por exemplo, o Get, o List e o Update. Então, bora partir para o Get aí nessas próximas aulas, beleza? Bom, vamos começar, então, fazendo o Setup aqui para o Test Unitario. Application, Vídeo e vamos ter o Get. Get Vídeo, ok, Get Vídeo.

**[00:52]** Bom, a gente vai seguir, igual a gente seguiu nos outros aqui. Deixa eu só pegar aqui a Base da Fixer, ok? Então, a gente vai criar dois caras aqui, né? O Create Vídeo Teste, a gente está usando o Single Var, né? Create Vídeo Teste, ok, então. Vamos criar uma nova classe. Create Vídeo Teste. Boa! Esse cara vai ser public mesmo, por enquanto. Daqui a pouco a gente volta nele e vamos criar o Create Vídeo Teste Fixer. Create Vídeo Teste Fixer.

**[01:45]** Ok, esse cara aqui, ele vai acabar sendo public também, como você já está aí lá no construtor do teste. Bom, certezinha tudo aqui. Agora sim, esse cara vai implementar, na verdade herdar, né? Implementar a nossa Vídeo Teste Fixer Base. E bom, vamos aí já, então, criar também a Fixer Collection. Public, class, Create Vídeo Teste Fixer Collection, que implementa o V Collection Fixer, na verdade. Boa!

**[02:36]** Dá um pouquinho mais de zoom aqui, só para melhorar. Ok! Bom, perfeito, então. A Fixer é isso, né? A gente só coloca aqui também o nosso Fixer Definition, né? Na verdade, Collection Definition. Com o NameOf da nossa Fixer. Boa! Vamos lá no nosso teste. Esse carinha aqui, então. A gente já vai falar, então, que ele vai ter um Private, Video Only, Create Vídeo Teste Fixer, e esse cara vai, né? Opa, na verdade vai ser o nosso Fixer.

**[03:25]** E aí o construtor desse cara vai receber. Vamos lá. Generate Constructor, ou Fixer, ok. Posso passar aqui para um Expression, beleza. E bom, Create Vídeo Teste, né? Create Vídeo Teste Fixer vai receber a Fixer, vou colocar aqui. E aqui a gente fala qual é a Collection que ele vai trabalhar. Collection, e aí vai ser o NameOf, nosso Create Vídeo Teste Fixer. Boa! Ah, bom, perfeito aqui. Vou só, está quebrando a linha aqui já, né? Está só, boa. Vamos criar aqui o nosso primeiro cara, né? Que vai ser um Fact. Ok. A gente coloca um Trait também.

**[04:15]** E aqui Application, né? Application. A gente está no Get Vídeo, né? Get Vídeo. Traz Use Cases. Use Cases, ok. E o nosso Fact. A gente manda o Display Name como sendo o... Na verdade o nosso primeiro teste, né? Do Get Vídeo vai ser um Get Vídeo mesmo, né? Então, vou dar um Get aqui, né? Só para buscar mesmo, Get. Ainda não existe, né? Por isso que está reclamando. Aqui a gente coloca, então, Public. Por enquanto, Void, né? Get. E, bom, e aí a gente vai escrever o nosso teste aqui. Bom, criamos, então, aí a nossa Create Vídeo Teste, né? O teste para o nosso Create Vídeo.

**[05:01]** Ah, aqui eu acabei. Name of, né? Na verdade. Criamos aí também o nosso... A nossa estrutura para o primeiro teste, que vai só fazer o Get. E também, né? A nossa fixture aí em tese está criada. Bom, essa aula aqui vai ser só essa estrutura base. Aí na próxima aula a gente parte ali para aquele primeiro teste, né? E foca em escrever ele, né? Fazer o nosso Get. E esse aqui vai ser o Get, o caminho feliz do Get. A gente foca em fazer esse teste e ver se vai retornar certinho, beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Abração! Valeu!

---

← [Implementando a limpeza do storage de videos no use case CreateVideo](../m16-videos-use-cases/f336-m16-a51-implementando-a-limpeza-do-storage-de-videos-no.md) · [Testando o caminho feliz do GetVideo](../m16-videos-use-cases/f336-m16-a53-testando-o-caminho-feliz-do-getvideo.md) →
