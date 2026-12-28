---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 44
titulo: "Testando a limpeza do storage no use case DeleteVideo"
duracao: "08:10"
status: transcrita
conteudo_id: 9981
video_id: "11b3c2fc-5e22-4097-b334-121c06ee696b"
temas: []
---

# Testando a limpeza do storage no use case DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a43-implementando-o-fluxo-feliz-do-deletevideo.md) · [Implementando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a45-implementando-a-limpeza-do-storage-no-use-case.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai entrar para o segmento, né? A gente vai fazer o teste agora. E a gente vai partir para remover o storage também. Então vamos lá no nosso... DeleteVideotesteFixo... Perdão, né? Na verdade, DeleteVideoteste... Foder o nosso DeleteVideoteste aqui. Perfeito, vamos aqui. Ah, penso aqui... Ah, esse cara aqui acabou que faltou o OutIt, né? OutIt... E aqui precisa ser esse aqui. Aí eu trago o retreading... Perfeito. E vamos rodar esse cara... Novamente, só para garantir que tá tudo ok.

**[00:46]** Aqui ele passou, mas foi muito rápido a execução desse cara, então acabou que ele... Mesmo sem o OutIt... Foi rápido e aqui já tinha executado, mas é bom ter o OutIt aqui para evitar qualquer problema. Ok, continuar passando ali, né? Chamou esses carinhas aqui, certinho, exatamente o que a gente precisava. E agora a gente parte para a questão do storage, né? Por enquanto a gente vai deixar esse cara aqui. Porque se a gente for ver, esse cara aqui, ele não tinha nenhuma imagem, né? Ou pegava nenhum vídeo, né? Nenhuma mídia. Então a gente realmente nem precisava escolher nada. Eu vou fazer um outro carinha, exatamente igual. Vou criar ele aqui. Só que nesse novo carinha, é Delete Vídeo With All Mídias.

**[01:35]** Delete Vídeo With All Mídias and Clear Storage. Deletar o vídeo com todas as mídias e limpar o storage. Vai ser a mesma coisa, porém o nosso vídeo Example aqui. A gente vai ter também... até a gente tinha um vídeo já com todas as imagens, vamos ver. É, acho que não tinha não, mas vamos lá. Então vai ser Vídeo Example. .updateMidia E aí a gente vai ter que ir na fixture.

**[02:28]** fixture.getValidMidiaPath Ok. Mesma coisa que a gente vai fazer para o trailer. updateMidia Na verdade é updateTrailer. Ok, então agora esse vídeo que eu vou deletar, ele tem os dois, né? Ele tem o mídia e tem o trailer também. E aí eu crio o input com o id. Beleza, vai retornar esse cara. Aí eu vou chamar o render ali, esperar, né? Verificar se o repositório executou, vai executar por igual. Porém agora vai ter os dois carinhas aqui que eu preciso testar também. Se ele realmente chamou o delete para os dois carinhas. Então o vídeo aqui, ele vai ter um novo cara. Vamos criar aqui primeiro. Vai ser um block. eStorageService E aí vai ser StorageService Ok.

**[03:21]** Bem aqui então eu vou adicionar também o nosso StorageService. StorageService.publish Tá reclamando, né? Porque o nosso SDK não aceita ainda, mas ok. A gente vai fazer isso na próxima aula. E aqui eu preciso verificar se ele chamou o StorageService duas vezes, né? StorageService. Verify. Na verdade eu vou verificar cada um deles, né? Então primeiro eu vou verificar se ele chamou uma vez com o nome da nossa mídia, né? E aí eu posso usar o end, end with, né? Vamos lá. Ele chamou o delete, né?

**[04:09]** Aí o delete vai ter um cancelation token e um path, né? Então esse file path aqui, eu posso passar o it.isn Na verdade é isn, né? Vamos ver se ele vai respeitar outra vez. it.is vai ser um string. Mas ao final, né? filePath Eu preciso que o filePath filePath.endWith E aí esse cara vai ser salvo, né? Quando a gente salva, a gente coloca um traço ali. Mas na verdade não, né?

**[04:55]** Quando a gente salva, né? Mas aqui ele já vai vir do nosso vídeo. Então na verdade eu preciso somente que o filePath bata, né? Com o vídeo.example vídeo.example Na verdade, vídeo.example, né? ponto Posso fazer uma lista, né? Vai ser melhor aqui. Vamos aqui. Vamos voltar aqui. var, né? Vai ser filePath igual a newList de string E aí eu coloco esses dois caras aqui.

**[05:40]** Que vai ser o nosso vídeo.media.path filePath, na verdade. filePath e vídeo.example.media ponto filePath também Na verdade esse aqui é o trailer. Perfeito. Deixa eu só quebrar esse cara. Ok. E aqui só garantir que a gente colocou. A gente sabe que vai ter mesmo. Aqui só para facilitar a nossa vida, vai ser o filePath ponto contents E aí a gente passa o nosso filePath Ok? Então o filePath a gente só tem que conter, né?

**[06:33]** Esse filePath foi chamado aqui. Perfeito. E o segundo parâmetro vai ser qualquer cancellation token mesmo. id.ign cancellation token E qualquer um. Ok. E eu gostaria, né? Eu deveria, na verdade, né? Esse cara deveria ser chamado duas vezes. Então eu vou colocar aqui times opa times ponto exactly true Ok. Ser chamado duas vezes. E também eu vou fazer a mesma coisa para eu garantir que ele só foi chamado duas vezes, né? E até com qualquer id.ign com qualquer string ele tem que ser chamado apenas duas vezes também, né?

**[07:25]** Para garantir que não foi chamado mais vezes por algum outro motivo. Então, perfeito. Só para garantir que ele vai ser chamado duas vezes sempre, certinho. E vamos lá, então. Vou rodar esse teste, né? Que na verdade vai quebrar. Não vai passar, né? Ok. Tá reclamando aqui, né? Que deleteVideo não recebe três itens. E agora a gente vai lá, então, para fazer ele receber de fato. Então eu vou partir para a implementação. Na verdade, né? Essa aula já está chegando ali perto dos 10 minutos. A implementação fica para a próxima aula, então. A gente viu ali que o teste está quebrando. É o que a gente esperava. E agora a gente parte para implementar de fato aqui e fazer o teste passar. Mas a gente faz isso na próxima aula, beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Valeu. Abraço.

---

← [Implementando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a43-implementando-o-fluxo-feliz-do-deletevideo.md) · [Implementando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a45-implementando-a-limpeza-do-storage-no-use-case.md) →
