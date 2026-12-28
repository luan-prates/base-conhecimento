---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 34
titulo: "Finalizando os métodos de alteração de status da midia no agregado video"
duracao: "05:31"
status: transcrita
conteudo_id: 9611
video_id: "2ac4d9b1-3ac7-43ea-a269-7de3e9ba61e9"
temas: []
---

# Finalizando os métodos de alteração de status da midia no agregado video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Criando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a33-criando-os-metodos-de-alteracao-de-status-da.md) · [Criando relacionamento com categorias](../m15-domain-video/f336-m15-a35-criando-relacionamento-com-categorias.md) →

## Transcrição

**[00:00]** Opa! Fala, pessoal! Seja muito bem-vindo e muito bem-vinda a mais uma aula. Bom, nessa aula que vamos dar para o segmento, então, né, a gente já fez o updateAsSentToEncode e vamos pegar agora o nosso outro método, né, deixa eu só pegar ele aqui, qual que é? A mídia, que é o updateAsEncoded, né, e a gente vai receber a URL, né, do arquivo encodado, ok? UpdateAsEncoded, então vamos lá. Vou vir aqui no nosso vídeo teste, vou criar um carinha exatamente igual a esse aqui que eu fiz, aqui embaixo. Só que esse vai ser updateAsEncoded, encoded, e aqui também eu vou pegar updateAsEncoded.

**[00:53]** Na verdade, eu vou copiar esse cara aqui, esse carinha aqui. Também vou tirar esse carinha aqui do meio, né, o trailer, vou passar para baixo e deixar tudo que é referente ao vídeo junto aqui. Beleza. Ok, então, updateAsEncoded, aqui a diferença é que eu vou chamar o updateAsEncoded e aí eu preciso passar uma string aqui que eu vou pegar um segundo, vergePath, encodedPath, vergeEncodedPath, e eu vou passar esse cara aqui. Então, após isso, o que eu preciso verificar é se aqui ficou como encodado, né, completed, ok, e também preciso verificar se a mídia, né, se o path dela, mídia.encodedPath should be, e aí tem que ser aquele encodado lá em cima, o vergeEncodedPath, ok?

**[01:56]** Coloquei ele aqui, belezinha, e bom, aqui não existe, então, não vai estar passando, mas vamos ver se o método está aqui, se o nosso teste, na verdade, está aqui. Está aqui. Ok, não está passando, né, conforme a gente esperava, vamos lá criar esse cara aqui. GenerateMethod, vamos acessar ele, ok, e vai ser bem parecido, né, o início aqui eu preciso fazer exatamente igual, que eu também já vou dar uma exception aqui, aqui a gente já pode deixar esse cara, e aí aqui vai ser, na verdade, updateAsEncoded, updateAsEncoded, ok? E esse carinha eu passo pra frente aqui.

**[02:46]** Bom, ok, updateAsEncoded, belezinha, e vamos ver, então, se vai dar certo isso aqui. Vou chamar esse cara, run, updateAsEncoded. Opa, e passando, belezinha, ok? E agora a gente vai fazer um outro teste também, que é a verificação desse exception aqui, vamos lá também, fazer exatamente igual a gente fez aqui em cima, updateAsEncoded, throws, né, e a gente vai fazer o updateAsEncoded, na verdade, aquele era updateAsCantToEncode, né, throws, e a gente vai fazer o outro teste, que é o updateAsEncoded, throws, updateAsEncoded, throws, and there is no reason, ok.

**[03:43]** Ok, então aqui é updateAsEncoded, AsEncoded, aí eu vou precisar de um, de um outro cara aqui, getValidPath, não é só pra passar ali, vai ser igual a nossa fixture, ponto getValidPath, getValidPath, getValidMediaPath, ok, eu vou passar, né, que agora eu preciso passar aqui um parâmetro, e esse cara na verdade vai ficar aqui, né, porque ele é o meu act, ok, e aí eu verifico aqui, né, there is no reason, foi isso mesmo, vamos rodar, rodar os dois, né, pra ver se não altera, perdão, não alterou nada, e, bom, não vai ter alterado, né, está bem parecido com o outro, vamos lá, belezinha, então, bom, aqueles métodos que alteravam status da entidade ali de mídia, né, a gente trouxe pro nosso agregado, porque o ideal é que o useCase, né, tudo que ele chama, ele chama através do agregado, ele não vai lá na entidade do agregado, lá no, né, no, no valueObject do agregado e chame métodos, eles chamem tudo pelo agregado, e o agregado que delega isso pras entidades, valueObjects ele acessa ali dentro dele, beleza, pra facilitar ali, né, as validações, também, garantir sempre a consistência, então, beleza, bom, nas próximas aulas a gente parte, então, pra trabalhar com as relações ali, né, que a gente vai ter no nosso vídeo, que vai ter bastante relações, e a gente vai fazer igual a gente fez as outras vezes, né, colocar algum, algumas vistas de ID, né, as relações vão

**[05:23]** ser através do ID, beleza? Muito obrigado por estar comigo mais uma aula, e até a próxima, abração, valeu!

---

← [Criando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a33-criando-os-metodos-de-alteracao-de-status-da.md) · [Criando relacionamento com categorias](../m15-domain-video/f336-m15-a35-criando-relacionamento-com-categorias.md) →
