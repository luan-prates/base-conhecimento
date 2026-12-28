---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 32
titulo: "Adicionando Trailer e Media ao agregado Video"
duracao: "07:17"
status: transcrita
conteudo_id: 9523
video_id: "acf88c01-7930-44b7-8d04-da2ea4ae599b"
temas: []
---

# Adicionando Trailer e Media ao agregado Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando a atualização do status da media](../m15-domain-video/f336-m15-a31-implementando-a-atualizacao-do-status-da-media.md) · [Criando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a33-criando-os-metodos-de-alteracao-de-status-da.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Na última aula a gente fechou as questões aqui da mídia, e nessa aula então a gente vai partir ali para colocar a mídia na nossa entidade de raiz de agregação vídeo, beleza? Então vamos lá, vamos puxar esse cara aqui, vamos lá no vídeo, na verdade vamos lá no teste primeiro. Unit test, domain, entity, a gente tem um vídeo aqui, vamos pegar aqui o nosso vídeo teste, né? E aí, novamente aqui no começo, logo que eu crio, eu quero me assegurar de que o vídeo é nu, ok? Então eu venho aqui e vai ter dois caras na verdade, né? O vídeo, na verdade é mídia, eu quero assegurar que a mídia é nu e também que o trailer é nu, ok?

**[00:45]** Essas duas questões aqui, então vamos lá, beleza? Bom, aqui ele está quebrando, né? Não preciso nem fazer esse teste aqui que a gente já sabe que vai quebrar, mas tem jeito, tenta rodar e não vai rodar, quebrou, beleza? Porque não tem mídia e não tem trailer lá no nosso vídeo, então agora a gente vai lá no nosso domain, entidade, vem aqui no vídeo e coloca esse cara. Então vamos criar aqui dois carinhas novos, que serão propriedades também, então propg, ok? Vai ser do tipo mídia, primeiro vai ser de fato mídia, própria mídia, e o segundo, propg, vai ser também do tipo mídia, que vai ser o trailer, trailer, ok?

**[01:32]** Beleza, a gente vai ter esses dois caras, né? O que ele está reclamando? Eu acho que é por causa dessas duas propriedades aqui que eu não coloquei que é nullable, né? Vamos aqui, colocar nullable nelas, nullable, nullable, beleza, agora são nullable, e belezinha, a gente tem as duas, e agora então vai criar e vai ficar nu. Vamos só confirmar aqui, você já pode chamar que ele continua nu. Certinho, bom, está nu, a primeira parte do teste é isso mesmo, e agora a gente vai fazer uns testes igual o que a gente fez na imagem, né? Deixa eu puxar esse cara aqui pra gente, que vai ser update mídia, update mídia, ok?

**[02:17]** Update mídia, beleza, aqui no update mídia, vem aqui, update mídia, beleza, aí eu pego um vídeo, né? Pego aqui na verdade um get valid media, media path, beleza, get valid media path, e aqui eu vou chamar esse cara, né? Que é o valid media path, valid path, beleza, aí eu dou um update mídia, update mídia, que não existe ainda, então ele vai reclamar, né? Update mídia, e aí após isso eu quero que o meu mídia não seja mais nu, e que o mídia.path, na verdade é file path agora, media file path, seja o valid path que eu passei, ok? Bom, é esse o teste, né? Está quebrando, então não vai passar, mas a gente vê que ele já aparece aqui, update mídia, vamos tentar detectar, quebrou, beleza, é isso mesmo, então vamos lá no vídeo implementar esse cara.

**[03:15]** Novamente, vai ser igualzinho aqui o que a gente já fez, e vai ser o update mídia, update mídia, ok? String path, belezinha, né? Posso ser path mesmo, new, mídia.path, beleza, aqui ele está reclamando, por quê? I think I need to convert, acho que eu coloquei aqui banner, né? E já vai a new mídia.path, beleza. Vamos ver agora então se o nosso teste passa, update mídia, opa, algo ainda deu errado. Mídia does not contain a definition for file path, perdão, vamos lá então, roda a escala. Belezinha, update mídia rolou, atualizou a mídia e show. Agora a gente vai fazer um cara exatamente igual para o trailer, né?

**[04:13]** Update trailer, beleza, vai ser a mesma coisa, só que em vez de update mídia eu vou dar update trailer, beleza. E aqui eu espero então que na verdade, trailer, beleza. E não existe, né? Vamos só ver aqui se ele já apareceu. Update trailer, ok, tenta rodar, não vai rodar, então ok, estamos aí no seguinte DVD, é um RED, vamos lá então para o vídeo e vamos implementar esse cara. Deixa eu só dar um espacinho aqui entre esses dois e implementar esse cara. Vou também dar um espaço entre esses dois aqui, ah, espaço já estava, né? Então, update trailer, aqui vai ser path e aí então trailer vai ser igual a new mídia, belezinha.

**[05:01]** Bom, então é o que a gente colocou aqui, update trailer, vai atualizar o trailer, vamos ver se isso vai ser o que vai acontecer de fato. Bom, belezinha também, é o que aconteceu realmente, ok, então show. Bom, outro ponto também é que não é legal a gente ter métodos que serão chamados direto. Por exemplo, digamos lá que eu tenho um vídeo aqui, o velho de vídeo, e aí ele agora tem um trailer, opa, velho de vídeo tem um trailer, cadê o trailer? Cadê o trailer?

**[05:51]** Será que ele não está pegando aqui? Ah, na verdade pegou o velho de vídeo, aí ele vai ter um trailer aqui, e aí por algum motivo eu tento fazer isso aqui, update, show, aí o compadre já acabou preenchendo aquele negócio lá, update as encoded, né? E aí digamos que eu passo aqui uma URL de encode. Isso aqui não é para acontecer, né? Para alguém fazer isso, para alguém atualizar com o encodado, vai ter que ser através do próprio vídeo, através do agregado, então a gente vai acabar expondo esses métodos de atualização ali, aqui, direto no nosso agregado, na nossa raiz de agregação e entidade vídeo, porque é ela quem vai receber isso e executar ele internamente.

**[06:54]** Então na próxima aula a gente vai pegar aqueles métodos que a gente fez de atualizar a nossa entidade mídia e vai expor no nosso agregado, beleza? É isso aí que a gente vai fazer na próxima aula, então muito obrigado por estar comigo mais uma aula e até lá. Abração, valeu. Ah, e perdão, né? Só aqui, né? Queria arrancar esse cara daqui para não dar problema, beleza? Valeu, até a próxima aula.

---

← [Implementando a atualização do status da media](../m15-domain-video/f336-m15-a31-implementando-a-atualizacao-do-status-da-media.md) · [Criando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a33-criando-os-metodos-de-alteracao-de-status-da.md) →
