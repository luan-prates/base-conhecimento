---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 11
titulo: "Criando regra de negócio para os campos de upload"
duracao: "06:53"
status: transcrita
conteudo_id: 11972
video_id: "354172b1-7bec-4b82-8ef9-c66d229f4ecf"
temas: []
---

# Criando regra de negócio para os campos de upload

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Implementação do serviço de validação do video](../m19-video-entidade/f344-m19-a10-implementacao-do-servico-de-validacao-do-video.md) · [Criando test data builder](../m19-video-entidade/f344-m19-a12-criando-test-data-builder.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continua a nossa saga aqui no nosso CodeFlix, nosso admin do catálogo. Agora vamos criar as operações de negócio em cima desses uploads, desses arquivos. A gente viu que, até o momento, a preocupação com o armazenamento, com a manipulação do arquivo, não é da alçada, além das nossas entidades, do agregado de vídeo. Essa preocupação vai ficar na camada de aplicação que a gente vai fazer depois. Então, o que a gente vai se preocupar é, em termos das mudanças, desses arquivos dentro do agregado de vídeo. Então, vamos aqui para o nosso agregado. As operações são muito simples, não tem nenhuma outra lógica que a gente tenha que acrescentar.

**[00:47]** Nós vamos receber os novos objetos de valores e armazená-los nas suas respectivas variáveis. Então, até mesmo para poder dar uma ênfase diferente para não usar o change, vamos colocar assim, quando eu estou fazendo upload novamente de um banner, de um thumbnail, de um trailer, de um vídeo, eu estou fazendo um replace, a gente está colocando ali no lugar. Mesmo que eu não tenha nenhum deles, eu posso ter criado o vídeo ali, não tenho o upload, vou fazendo aos pouquinhos. Então, a gente está fazendo o replace de qualquer forma. Poderia ser change também. Então, essas são as regras que a gente tem.

**[01:34]** Mas nós temos uma regra muito importante que vai ser decisiva para que o vídeo seja publicado, porque o vídeo só vai aparecer lá para o assinante da nossa aplicação quando o expublished for igual a true. E ele vai ser igual a true quando tiver trailer e vídeo. Poderia depois ter uma regra, trailer, sinceramente, eu não precisaria, mas a gente vai ter um trailer. Dado essa situação, então, nós vamos ter que, em algumas operações de negócio que vão acontecer dentro do agregado, verificar se esses dois estão completed, porque, como eles são vídeos audiovisual, inclusive, eu até fiz uma mudança, eu tenho que fazer uma mudança aqui.

**[02:32]** Aqui é thumbnail half, eu coloquei thumbnail... repetindo aqui também, eu acho que eu tinha mudado aqui em cima também. Então, como eles são audiovisual, tem lá a questão do status, a gente tem o completed. Então, só depois deles passarem por isso aqui que a gente vai poder publicar. Aí vamos pensar que a propriedade expublished vai ser modificada toda vez que eu tiver uma modificação no trailer e no vídeo. Então, para poder fazer isso, e no vídeo. Então, para poder ter uma boa separação dessa lógica que a gente precisa, eu vou criar aqui um método privado que eu vou colocar assim, mark...

**[03:34]** published... e estou colocando o privado, porque isso não vai ser acessível fora, apenas para a gente poder dimensionar melhor. Eu quero analisar se eu tiver trailer e... se eu tiver vídeo. São as duas restrições. E ainda, e trailer.status. Ainda, e trailer.status é igual a audio, vídeo, mídia e status. Completed. E o vídeo também for completado, aí sim eu vou ter o expublished igual a true.

**[04:20]** Portanto, eu tenho que usar esse método quando eu faço um replace. Do trailer, quando eu faço um replace do vídeo, a gente tem mais um lugar que é modificado, que pode ser modificado, esses uploads aqui, justamente aqui. Então, vídeo... mais expublished. Pronto. Então, eu costumo falar que quando a gente está trabalhando com o Domain Dream Design e orientação a objetos, que o Domain Dream Design cabe também em outros paradigmas, mas a gente trabalha com a essência da orientação a objetos que a gente acaba esquecendo por conta dos URMs, que a gente tende a criar aquela anemia que as classes somente com setters e getters, somente com as propriedades, e não tem as operações.

**[05:29]** Então, toda vez que eu tiver trailer e vídeo modificado, a gente vai tentar publicar esse vídeo. E aí ele vai estar com as informações necessárias para que as pessoas possam assistir. Poderia também ter outras regras. Então, aqui, pessoal, a gente fecha as operações de negócio do agregado. Está faltando aqui o terceiro builder, que não vai ter muita diferença conforme o que a gente já trabalhou aqui no curso, mas acho que ao completar até esse momento o agregado de vídeo, a gente já tem um conhecimento muito bacana para poder fazer modelagens com o Domain Drain Design.

**[06:16]** Mas é o que eu falei. Uma boa modelagem requer experiência ali do domínio, que você tenha também boas entrevistas com seus domain experts, e que você vá fazendo e refinando, sempre lembrando que não é perfeito o que você está fazendo. Sempre tem algum detalhe que pode ser melhorado, tanto para poder descrever melhor o problema, quanto também para poder deixar o código mais fácil de refatorar ao longo do tempo. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Implementação do serviço de validação do video](../m19-video-entidade/f344-m19-a10-implementacao-do-servico-de-validacao-do-video.md) · [Criando test data builder](../m19-video-entidade/f344-m19-a12-criando-test-data-builder.md) →
