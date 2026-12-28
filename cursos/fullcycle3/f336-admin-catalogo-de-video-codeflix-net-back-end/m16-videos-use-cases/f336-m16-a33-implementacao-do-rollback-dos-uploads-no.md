---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 33
titulo: "Implementação do rollback dos uploads no CreateVideo"
duracao: "05:49"
status: transcrita
conteudo_id: 9970
video_id: "d6dd00c8-dd3b-4eee-bb5a-1fbce735a46b"
temas: []
---

# Implementação do rollback dos uploads no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste do use case CreateVideo com compensação nos uploads em caso de falha](../m16-videos-use-cases/f336-m16-a32-teste-do-use-case-createvideo-com-compensacao-nos.md) · [Setup dos testes do use case UploadMedias](../m16-videos-use-cases/f336-m16-a34-setup-dos-testes-do-use-case-uploadmedias.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Bom, na última aula a gente fez o teste e agora a gente vai partir então para a implementação desse cara. Vem aqui o vídeo, né? Na verdade, esse delete, ele nem existe ainda. Vamos ver se dá pra gente criar. Generate delete. Ok. Bom, agora ele existe aqui na nossa interface. É um cara que pode ser void mesmo, a gente só vai chamar o delete, né? Se não der erro, vai deletar. Se der erro, a gente sabe que vai de um exception, alguma coisa ali. Então, ok. String, né? Vamos colocar filename, filepath. Acho que são duas palavras, então filepath assim. Ok, cancelei um pouco, cancelei.

**[00:46]** Deixa eu ver. Beleza. Ah, tá. Na verdade, ele retorna um test, né? Vai ser assim então. Então, ok. Pronto, já temos o delete aí. Aqui ele já vai parar, né? O delete. Ah, engraçado aqui. Argumento not converged to mock times. Eu não sei como se coloca. Times, ponto, onze, exactly. Ah, boa. Exactly two. Perfeito. Então, vamos lá no nosso create video. Então, agora que a gente criou a interface, o nosso storage já vai ter um rollback. Porém, esse rollback, a gente não vai tratar só aqui dentro. A gente vai acabar tratando aqui. Validar ali os relacionamentos, aí tá tranquilo.

**[01:34]** E daqui pra baixo que vai começar essa questão que eu preciso do rollback. Se aqui der tudo certo, beleza minha. Vou lá no return até aqui. Perfeito. Deixa quebrado aqui também, né? Beleza. E no caso de alguma exception, aí eu dou esse throw realmente pra relançar a exception pra fora. Mas eu preciso atuar aqui no rollback. Então, eu vou primeiro verificar o que eu preciso. Eu verifico if video.thumb is not null. Se não for null, aí eu chamo então o nosso storage.service.

**[02:25]** Storage.service.delete. E aí pra esse cara eu passo o video.thumb. E o cancellation token que eu tenho aqui. Ah, é verdade. A gente tá reclamando aqui que tem que ser video.thumb.pass. Perfeito. E assim por diante. Mesma coisa para o nosso ThumbHouse. Bom, se não tiver, eu venho aqui e mando o ThumbHouse. É desse desistir, né? Porque aí a gente só tá preenchendo se for salvo, né? Se realmente rodar ali o upload ok. Então por isso que a gente pode verificar por aqui. Banner.storage.service.delete.video.banner. E perfeito.

**[03:15]** E aí a gente verifica cada um, exclui do nosso upload e retorna. E joga o exception, né? Ele não vai ter dado o commit, então não inseriu nada no ban. Então até aqui tudo certo. Tem uma outra orquestração que será necessária, que vai ser a mensagem, quando a gente lançar a mensagem. Mas a gente ainda não tá comendo a mensagem, a gente vai ter um capítulo à parte pra tratar a mensagem ali. Ok? Então esse carinha aqui, eu posso também, já viro aqui. Ah, o control. não rolou. Deixa eu tentar de novo. .extract method, que vai ser o clearStorage. Ok? Que vai limpar o storage ali, fazendo um rollback, né? E aí eu pego o vídeo na session token e chamo todos aqui, né?

**[04:02]** Vídeo, thumb e assim por diante. Ok? E bom, perfeito. Vamos ver aí se o nosso teste vai estar passando, se vai chamar realmente esse rollback. Run. Pra dar todos, né? Já pra garantir que tá tudo certinho. E perfeito, né? O nosso teste é esse aqui, com rollback. Então tá dizendo que foi o que vocês criaram, né? E aí pra gente garantir, por exemplo, vamos dar o nome de uma dessas carinhas aqui, só pra garantir que ele tá chamando certinho, né? Vai ser o thumb000 aqui. Na verdade vamos dar o nome da thumb que ele retorna, né? Ele vai retornar thumb000. Então, no fim, ele vai acabar não chamando com esse nome. E aí é pra dar erro. Vamos confirmar se é esse mesmo processo aí.

**[04:51]** Se vai realmente dar o erro, caso não tenha. E boa. Não era pra chamar dois, acabou chamando uma só, porque chamou duas vezes, na verdade, mas com um nome que não era aquele que a gente colocou aqui embaixo. Perfeito, então. Só garantir aqui, rolar de novo, né? Agora que a gente fez uma pequena alteração. E agora, então, o use case do CreateVideo, né? Caso ele não consiga salvar o vídeo, a gente já tem uma ação de compensação pra remover do storage, né? Questão de custo, questão de deixar lixo ali, vai subir de novo, duplicar, etc. Beleza? Bom, nessa aula foi isso. Acredito eu, então, que o nosso use case aqui do CreateVideo tá ok. A gente tem uma ação de compensação, tá validando, tá testando tudo. E tá tudo certinho, então. Na próxima aula a gente parte ali, né?

**[05:36]** Primeiro vamos fazer ali, tem um update também, tem um delete. Na próxima aula a gente parte pra um desses, beleza? Bom, muito obrigado por estar aqui comigo mais uma aula e até a próxima. Abração, valeu!

---

← [Teste do use case CreateVideo com compensação nos uploads em caso de falha](../m16-videos-use-cases/f336-m16-a32-teste-do-use-case-createvideo-com-compensacao-nos.md) · [Setup dos testes do use case UploadMedias](../m16-videos-use-cases/f336-m16-a34-setup-dos-testes-do-use-case-uploadmedias.md) →
