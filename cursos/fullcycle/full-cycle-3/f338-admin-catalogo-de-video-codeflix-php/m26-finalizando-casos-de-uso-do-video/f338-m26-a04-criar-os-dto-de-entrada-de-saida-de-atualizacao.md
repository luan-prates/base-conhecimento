---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 4
titulo: "Criar os dto de entrada de saída de atualização de vídeo"
duracao: "03:57"
status: transcrita
conteudo_id: 8733
video_id: "bd933fa4-e294-45f7-a2c0-4b43c4a76221"
temas: []
---

# Criar os dto de entrada de saída de atualização de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Melhorar o builder no basevideousecase](../m26-finalizando-casos-de-uso-do-video/f338-m26-a03-melhorar-o-builder-no-basevideousecase.md) · [Implementando o caso de uso de atualização do vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a05-implementando-o-caso-de-uso-de-atualizacao-do.md) →

## Transcrição

**[00:00]** então agora o que nós podemos fazer, não só podemos, nós vamos fazer agora que é justamente criar o nosso DTO de entrada quanto o DTO de saída de vídeo, então vamos começar aqui pelo de entrada primeiramente, o de entrada, cadê o nosso de entrada, esse daqui esse de entrada aqui, que é o Update Input Video DTO, ou DTO, como você quiser dizer ele vai ser bem semelhante ao de criação, então cadê o aqui de criação, vou pegar aqui posso copiar todos os atributos, a dinâmica é a mesma, lembrando que essa dinâmica ela pode ser particular, talvez você depois defina, ah o meu Update eu não vou trabalhar com upload de arquivos, por isso a gente cria o DTO separado, aí você vem aqui e tira isso, aí vai da estratégia de negócio, da necessidade do SEMA, do levantamento de requisitos, esse Rating aqui, importo e pronto, aí o que mais que eu preciso sempre no de entrada, no de entrada a gente sempre precisa do ID, que eu preciso saber qual o ID que eu vou editar, ou seja, qual a entidade que eu vou manipular, qual o registro único que eu vou trabalhar nessa intenção, no use case ela é a intenção, é o intento do SEMA, beleza, então precisa passar o ID e as demais informações, todas essas são obrigatórias, aí entra outros pontos também, que a categoria é obrigatório, Rating, eu posso obrigar ou não, depende, por exemplo, se você for trabalhar com Opened, quando você muda esse Opened de True para Falso, você não pode simplesmente usar o Update nessa propriedade, porque aí pensa o seguinte, aí entra um ponto bem importante agora, se você alterar esse Opened de True para Falso, por exemplo, então você não está mudando simplesmente o valor, você está

**[01:41]** mudando o estado da entidade, então nesse caso, assim como a gente fez na de categoria, de gender, que tinha um estado de ativo e desativo, então você precisaria ter um método na sua entidade, que mudaria o Opened para True ou outro para Falso, fazer o Toggle, não o que faz o Toggle, mas um que ativa, por exemplo, passa o Opened para True, outro que passa o Opened para Falso, então mudaria o estado da entidade, é importante entender isso, então logo aqui, eu posso não obrigar a informar esses itens, e o que eu vou falar assim, eu vou mudar apenas essas informações aqui, e apenas o Title e a Description, logo, obriga a informar apenas esse, as categorias também eu vou obrigar a informar, e vídeos, as mídias, eu deixo opcional, aí você pode trabalhar ou não, caso você não, para Update, eu não quero trabalhar com isso, aí você pode ter uma intente específica, só para trabalhar com Update de vídeos, as mídias do vídeo, toda vez que eu falo vídeo, porque fica meio redundante, é as mídias do vídeo, ok, então é importante entender essa dinâmica, de entrada, bem chuto, então perceba aqui, olha, os nossos GTO, por isso que a gente tem que pensar essa estratégia de não ficar copiando e colando, nosso GTO para Update de vídeo de entrada, já mudou, para o de Update, ou seja, para o de criação de vídeo, são gestões diferentes, embora eu copiei ali, perceba que muita coisa mudou, e elas mudam por motivos diferentes, isso é extremamente importante, o de saída, sim, esse também entra em relação a estratégia, mas de certa forma, sim, o de saída, ele vai ser a mesma coisa, pronto, mas sempre pensa, se eles

**[03:33]** tiverem que mudar por motivos diferentes, evita tentar reaproveitar o código nesse caso, nesse caso que não a repetição acidental, a repetição realmente necessária, beleza, o nosso GTO de entrada está aí, e o de saída também, e todos os alerts, e é importante você entender, foram dados, é isso aí, e bora para o nosso próximo vídeo.

---

← [Melhorar o builder no basevideousecase](../m26-finalizando-casos-de-uso-do-video/f338-m26-a03-melhorar-o-builder-no-basevideousecase.md) · [Implementando o caso de uso de atualização do vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a05-implementando-o-caso-de-uso-de-atualizacao-do.md) →
