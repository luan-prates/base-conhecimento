---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 62
titulo: "Verificando os casos de resultado vazio no ListVideos"
duracao: "04:20"
status: transcrita
conteudo_id: 10092
video_id: "37388fa6-3acd-4cfd-a2da-879cf05d3f2a"
temas: []
---

# Verificando os casos de resultado vazio no ListVideos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o cenário feliz do ListVideos](../m16-videos-use-cases/f336-m16-a61-implementando-o-cenario-feliz-do-listvideos.md) · [Iniciando refactoring do VideoModelOutput](../m16-videos-use-cases/f336-m16-a63-iniciando-refactoring-do-videomodeloutput.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai continuar então com os nossos testes neste vídeo. Porém, agora a gente vai fazer um pouquinho diferente. A gente vai fazer aquele teste, na verdade um pouco diferente, não é? Coisa que a gente já veio fazer nos outros testes, né? Nos outros agregados, que é acessar a visagem vazia também. A visagem vazia, ela também tem que trazer, né? Vazio ali, ela tem que... Ela não pode dar xref, ela não pode dar erro, ela tem que me trazer, né? Um array vazio, um search output ali vazio. E é isso que eu espero que aconteça. E é isso que a gente vai fazer. Então, eu vou reescrever aqui, né? List returns empty when there is no item, there is no videos.

**[00:51]** Quando não tem vídeo, retorna vazio. É isso que eu quero garantir que aconteça sempre. Será um comportamento que sempre vai acontecer. Então, vem aqui no example videos list. Este cara aqui não vai ter, vai ser vazio. Vou só fazer aqui, então, list... Opa, deixa eu voltar aqui. List video. Opa, está acontecendo. List video. Vai ser este cara, vai ser só um new aqui. Na verdade, a gente poderia fazer o inverso mesmo, né? Poderia pôr var aqui. Vamos voltar e deixar var aqui, então. E aqui vai ser um new list video.

**[01:40]** Vazio. Este video aqui, na verdade, tem que ser domain. Entity, né? Usar o radius, por causa do nome no space. Então, uma nova lista de vídeos aqui. Só apertava ali. Aí o input, eu uso este cara mesmo. Ok. O meu mock aqui, eu posso deixar ele retornar. Na verdade, eu nem preciso da lista, né? Eu posso fazer este new list vazio aqui no próprio retorno ali. Vou tirar este cara daqui. Vou tirar este cara. Quando eu buscar, dar um search aqui, aí eu posso deixar, quando eu buscar qualquer item mesmo, qualquer... No outro teste, a gente está verificando que ele vai... Mas a gente vai deixar assim. A gente vai deixar ele testando todos os itens aqui, né? Todos os itens do objeto.

**[02:26]** E aí o return aqui, que vai ser diferente. O nosso return, ele vai retornar este cara que está vazio. A nova lista. Ele vai retornar zero aqui, porque este cara está vazio. Aí vai retornar tudo igual. Já estava mesmo. Perfeito. Ok. A gente vai executar. E aí, ao final, eu preciso verificar se deu certinho aqui. Vou tirar estes caras aqui. Então, vai ser isso. Eu preciso verificar, então, se o total aqui, né? Ele tem que ser zero. E também se o headcount dos meus itens tem que ser zero. Headcount também sendo zero. É isso que a gente vai testar aqui. Vamos ver se vai passar.

**[03:14]** List returns empty when there is no videos. Na verdade, there are no videos, né? Quando não existem videos. Ou there is no video no singular. Ok. Passou também. Só vou corrigir este pequeno vacilo aqui. There is no video. Ok. Vamos rodar. Perfeito. Passando, né? Este é um teste um pouco bobo, né? Mas é mais para garantir que, poxa, no futuro alguém vai alterar algo e etc.

**[03:59]** Então, desde que estiver vazio, vai que algo quebra. Vai que algo, poxa, não retorna. Vai que, enfim. É um teste só para a gente garantir que no futuro, né? Garantir a regressão mesmo. Que o que a galera fizer no futuro desta aplicação não vai quebrar os comportamentos que a gente esperava no início dela. Beleza? Bom, nesta aula era isso. Muito obrigado pessoal que me fez mais uma aula. E até a próxima. Valeu. Abração.

---

← [Implementando o cenário feliz do ListVideos](../m16-videos-use-cases/f336-m16-a61-implementando-o-cenario-feliz-do-listvideos.md) · [Iniciando refactoring do VideoModelOutput](../m16-videos-use-cases/f336-m16-a63-iniciando-refactoring-do-videomodeloutput.md) →
