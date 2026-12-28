---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 85
titulo: "Testando o caso do id de castmember inválido"
duracao: "05:41"
status: transcrita
conteudo_id: 10156
video_id: "a1ce1ca7-09f9-4a47-8f89-1931aff4e61b"
temas: []
---

# Testando o caso do id de castmember inválido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o relacionamento com CastMember no UpdateVideo](../m16-videos-use-cases/f336-m16-a84-implementando-o-relacionamento-com-castmember-no.md) · [Testando update do video sem relacionamentos adicionando relacionamentos](../m16-videos-use-cases/f336-m16-a86-testando-update-do-video-sem-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na aula que a gente vai dar para o segmento, né, então, eu fecharei a parte do Cache Member com o nosso teste de, poxa, e quando eu reescrever um ID inválido, né, tem que dar exception. Igual a gente já veio fazendo aí com os outros relacionamentos. Vamos lá no nosso teste, então. Gente, teste, ok, aplication, vídeo, update vídeo, ok, update vídeo, testes, certo. Então, agora o nosso teste, bom, a gente já tem alguns aqui, né, update throws when invalid genre ID. A gente vai fazer um teste bem, bem parecido. A aula vai ser bem pequena, na verdade vai ser replicar esse teste aqui para o nosso Cache Member também, né. Aqui tem o category e agora a gente coloca aqui também o do Cache Member.

**[00:50]** Mas antes de resolver aqui esse errinho que ficou, porque, opa, deixa eu chegar aqui. Invalid. Ok. Bom, aqui está repetindo, né, update vídeos, throws, when invalid genre ID, na verdade Cache Member agora. When invalid Cache Member ID. Vou pegar esse cara, copiar aqui nesse cara de cima. Opa. Assim fica melhor. Vamos fazer um example vídeo, a gente vem fazendo. Example genre ID, belezinha. Invalid, opa, só que invalid example genre ID vai ser só example ID.

**[01:37]** Invalid genre ID vai ser invalid ID, invalid ID. Na verdade agora é um Cache Member, né. Ok, example ID, invalid ID. Input invalid list, example ID, ponto com Cache, né. Adicionei um invalid ali, o nosso invalid a nossa lista. E create list input, exemplo vídeo, input. Input invalid IDs list. Aqui na verdade a gente precisa colocar o nosso Cache Member IDs. Input invalid. Exemplo vídeo, ID ok, Cache Member IDs.

**[02:26]** Input invalid IDs list, beleza. Ok, lá no final eu preciso, na verdade aqui, genre repositórios, na verdade é o Cache Member repositórios. Cache Member repositórios, né. E aí ele vai tornar o exemplo IDs, aqui beleza, o vídeo tá ok. Ok, é o final. Preciso ver se é Related to Cache Member. Cache Member IDs are not found. Verifico aqui, verifico também se o nosso Cache Member foi chamado. E verifico se o Initial Port é o Cache Member. E verifico também se o nosso Cache Member foi chamado.

**[03:15]** E verifico se o Initial Port não foi chamado, né. Então vamos ver se esse teste aqui vai passar. Vou subir aqui. É, na verdade os dois aqui, né, porque eu alterei o nome de um outro. Ele ficou aqui também em stand-by. Mas vamos ver eles rodando. Opa! Update Video Trails when Invalid Cache Member. Esse cara aí ainda deu ruim. Expected Exceptional Message to Match Equivalent. Related Cache Member IDs are Invalid, but Related Category IDs are Invalid. Vamos lá então, que acho que... Deixa eu ver se meu input ficou certinho. Nosso input... Cache Member IDs.

**[04:02]** Vamos só ver aqui se está criando um bom Cache Member de ID mesmo. Passando no Cache Member de IDs. Então o nosso problema é lá no nosso código de produção. Realmente ficou com uma falha. Vamos lá então. Deixa eu só remover esses carinhas que a gente não precisa ver. Beleza. Na verdade ele continuou aparecendo aqui, mas ok. Use Cases. A gente vai lá no nosso vídeo. O Update. Update Video. Ok. Update Video. Vamos ver. Na verdade deve ter ficado algum errinho ali na hora de validar os Cache Members. Cache Members. Ok. Validate Cache Member IDs. Ok. Related Cache Member IDs not found.

**[04:50]** Ok. Vamos só colocar aqui igual então. Para o nosso teste que está dando ruim. Vamos ver. Ok. So. Esse de cima, esse de baixo, esse de baixo. Invés de Cache Member. Ok. Vamos ver então. Dá esse carinha. E boa. Passou. Tudo verdinho então. E bom, esse teste aí era realmente só para a gente verificar se na hora que a gente passasse um ID de Cache Member inválido realmente iria retornar. E retornou. Bom, era esse o teste aí. Essa aula. Na próxima aula a gente parte então para fazer uns últimos testes referentes ao relacionamento. Porque tem duas coisinhas que a gente vai testar e nas próximas aulas a gente faz esses testes.

**[05:37]** Só para a gente fechar de vez. Beleza? Muito obrigado por estar comigo e abração. Até a próxima aula.

---

← [Implementando o relacionamento com CastMember no UpdateVideo](../m16-videos-use-cases/f336-m16-a84-implementando-o-relacionamento-com-castmember-no.md) · [Testando update do video sem relacionamentos adicionando relacionamentos](../m16-videos-use-cases/f336-m16-a86-testando-update-do-video-sem-relacionamentos.md) →
