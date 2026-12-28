---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 13
titulo: "Caso de uso de deletar video com tdd"
duracao: "13:48"
status: transcrita
conteudo_id: 8742
video_id: "97b1fe4a-7787-4113-9c68-2a052a3ca3b7"
temas: []
---

# Caso de uso de deletar video com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Finalizando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a12-finalizando-o-caso-de-uso-de-listagem-do-videos.md) · [Boas-vindas ao módulo de infra de videos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a01-boas-vindas-ao-modulo-de-infra-de-videos.md) →

## Transcrição

**[00:00]** Então agora nós vamos criar aqui o nosso teste unitário para o nosso use case de deletar um vídeo. Tanto o nosso teste unitário, também já estou no processo de TDD. Então, primeira coisa, vamos em cria de teste, posso criar esse cara manualmente ou por aqui mesmo, aí fica até o seu critério, a gosto do freguês. Cria de vídeo, vou criar então o nosso deleteVideoUseCaseUnityTeste, nunca esqueço o sufixo teste. Se eu copiar o namespace de algum outro, vai de um outro que faz mais sentido, este. Vou limpar aqui. Namespace está ok, agora é só o nome que eu preciso atualizar. DeleteVideoUseCaseUnityTeste, já tem o arquivo com o nome da classe, e vamos criar o nosso primeiro teste. Primeira coisa, cheguei na mesma linha que a gente fez os outros. Chega o nosso use case, recebe new, nosso use case vai se chamar deleteVideoUseCase, então agora vamos definir o namespace deste cara. Use, que vai ficar dentro de core, use case, video, delete, com o nome de delete

**[01:48]** video use case. Está dando erro, obviamente, porque esta classe não existe. Vamos agora criar esta class, seguindo aqui para fazer passar, se eu rodo aqui vai falhar, tem que falhar mesmo. UseCase, de video, então vou criar agora, se eu só copiar o nome da classe, com o nome de delete, eu crio a nossa classe. Vou definir o namespace dela, vou colocar simplesmente alguma inserção, rodam e passou. Próximo passo, já vou definir qual que é o que que eu vou injetar aqui nela, então vou falar que eu vou precisar de injetar um repositório, qual atributos vai ter? Repositório, e eu vou mocar o repositório. Se eu copiar o repositório de algum outro lugar, aqui por exemplo. Eu vou ter um método delete, ele vai ser chamado uma vez, por enquanto eu não vou colocar esse 11, vou comentar aqui, e ele retorna true, vai indicar que foi deletado. Perfeito. Lembrando, se eu

**[03:29]** quiser também utilizar o findby aí, poderia, onde retornaria a própria entidade, mas aí entra um ponto de estratégia, que por exemplo, se eu usar o usecase de deletar, eu preciso primeiramente encontrar o vídeo, para depois deletar ele, ou eu posso simplesmente mandar deletar, se a camada de infra não encontra, ela só recebe, eu acho que assim é muito mais sentido, do que ter que fazer dois procedimentos, o primeiro consulta, para depois, fica meio que duplicado. Agora que eu passo o nosso mock do repositório. A vantagem de a gente copiar, é que a gente não importou essas classes. Pronto, agora importei certinho. Ok, ok, ok, ok. Agora eu vou lá no nosso usecase, e definir isso daqui, essa dependência.

**[04:25]** Se eu rodar agora, vai falhar, tem que falhar mesmo. Vou criar aqui o nosso construtor. O tipo que a gente vai estar injetando aqui, é justamente um vídeo de repositório interface. Eu já pusei aqui um marker close, para não esquecer. O tipo desse atributo, é vídeo de repositório interface, importo isso, com o nome de repositor. Perfeito, se eu rodar aqui agora, já tem que passar. Já passou. Então, a estrutura do nosso delete, está pronta.

**[05:15]** Então, agora já vou garantir que vai chamar o nosso metadelete. Ok, agora eu falo. Ou seja, eu vou definir, antes do nosso delete, eu vou definir o nosso metaseq. Aqui no metaseq, eu vou receber o meu GTO de entrada. Vou colocar o nome dos outros GTOs, só para não ter erro, assim, só para a gente seguir a mesma linha de GTOs. Delete. Beleza. Delete. Input. GTO. No caso, vídeo de GTO, mesmo. Eu já defini o meu namespace desse cara, e eu vou falar também, já, como a gente já está acostumado.

**[06:01]** Pega aqui o response. Agora eu faço um assert instanceof. Instanceof. A gente espera que agora seja um delete. Output. A gente espera que o nosso metaseq retorna isso. Beleza. E aqui eu vou definir o namespace dos nossos GTOs. Então, tem o nosso input e o nosso output.

**[07:08]** Perfeito. Agora eu venho aqui e crio o nosso metaseq. Antes de terminar o metaseq, a gente já criou os nossos GTOs. Então, eu crio o nosso diretório GTO. Aqui dentro do GTO, eu vou criar o nosso GTO de entrada. GTO de entrada. Estou fazendo mais rápido porque a gente já viu tanto isso, e o procedimento é até natural. Temos o nosso GTO de entrada. Deixa eu criar aqui o nosso GTO de saída. O nosso output. Perfeito. Eu defini o namespace deles. No de entrada, deixa eu copiar aqui o nome. O de saída.

**[07:56]** O nosso construtor. Construct. Basicamente aqui no construtor, eu vou ter só um atributo. Público. Eu vou ter só um atributo. Público. Que vai ser do tipo boolean. Com qual? Enxargue se deletou ou não. Deleted. Perfeito. Falando se deletou ou não. Então, esse é o nosso de entrada, o nosso de saída. Não ctrl-c, ctrl-v aqui. No de entrada agora. O de entrada. O input.

**[08:42]** Eu só preciso do id. Eu vou receber aqui, apenas o id. O string id. Do bit que eu vou deletar. Só isso e nada mais. Digitou ok. E agora aqui vem o nosso próprio use case. Cadê o nosso use case? E, já trabalhar nele. Eu já defini aqui o nosso de entrada. O nosso de entrada. Este. E aqui eu retorno um alt-put. Perfeito.

**[09:38]** Não está importando. Perfeito. Não está importando. E não importou. Meu VSCode não importou. Eu vou até aqui manualmente. Não tem problema não. Eu pego do próprio teste. E. Está dando um erro. Depois eu verifico por que está dando esse erro. Vamos continuar com o procedimento. Vamos ver se jogou bem na própria gente. Vamos no response. Vou chamar de. DeleteTest. Vamos no repositório. Vamos no metadelete. No delete a gente passa o id.

**[10:24]** Que é o id da nossa entidade. Que está no nosso input. Id. Ele retorna um pro ou falso. E agora eu faço aqui um return. New. Nosso digitou de saída. E aqui eu passo nele. O que é que tem no nosso digitou de saída mesmo? Abre ele aqui de novo. O deleteTest. Com o estado. Indicando se foi deletado ou não. Aqui está pronto. Daqui a pouco eu vejo por que esses erros. Aqui estou ok. Deixa eu rolar aqui para ver se tem alguma coisa da inteligência. Alguma coisa do tipo. Ctrl Alt F. Normalmente o nosso metadelete aqui tem um erro. Nosso digitou. Vou olhar aqui por que.

**[11:13]** Namespace. OurVideos. Delete. DeleteUseCase. Aqui faltou um ok. Esse cara está passando um strange. Vamos fazer aqui um desmock. MockInputDigitou. Agora sim. MockInputDigitou. Return. Mockery. Mock. E aqui eu vou marcar o nosso digitou.

**[12:00]** E eu passo aqui. E eu passo simplesmente o id. Vou gerar um id randômico aqui. O id. Random. Perfeito. Digitou mockado. Teste ok. E agora deixa eu rolar aqui de novo o teste. Para ver se tem algum erro ali. Se é só a inteligência ou se realmente tem erro. Ctrl Alt F. Dá um erro. Erro mesmo. Erro aqui na linha 5 deste cara. TotalError. Deixa eu colocar o namespace correto.

**[12:53]** OurUseVideos. Perfeito. Deixa eu ver se ficou certinho. Digitou. Faltou aqui. Digitou. Já parou de acusar os erros. Ctrl Alt F. Ainda tem um erro grave aqui. No nosso personagem. O nosso personagem. Ainda tem um erro grave aqui. No nosso DeleteVideosCase. Rolei um Ctrl Alt F no arquivo que não era de teste. Para rolar de novo. Ctrl Alt F.

**[13:38]** Agora sim. E deixa eu rodar todos os testes. Para ver se está tudo ok. Ctrl Alt L. Olha lá. Deu certo. Passou também.

---

← [Finalizando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a12-finalizando-o-caso-de-uso-de-listagem-do-videos.md) · [Boas-vindas ao módulo de infra de videos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a01-boas-vindas-ao-modulo-de-infra-de-videos.md) →
