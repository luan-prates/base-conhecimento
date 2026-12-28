---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 82
titulo: "Implementando o relacionamento com categorias no UpdateVideo"
duracao: "05:47"
status: transcrita
conteudo_id: 10153
video_id: "2b6cb30a-b9ce-4df0-a5cd-682e8070a9d8"
temas: []
---

# Implementando o relacionamento com categorias no UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o UpdateVideo recebendo relacionamentos com categorias](../m16-videos-use-cases/f336-m16-a81-testando-o-updatevideo-recebendo-relacionamentos.md) · [Testando o caso de id de categoria inválido](../m16-videos-use-cases/f336-m16-a83-testando-o-caso-de-id-de-categoria-invalido.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindas. Bom, nessa aula aqui a gente vai continuar. Então, na última aula a gente fez ali a questão dos validates, na verdade, do category, né? A questão do teste. E agora a gente vai, de fato, implementar, né? Vamos só ver o que que tá quebrando aqui, pra gente já ajeitar o que quebrou. Cannot create an instance, né? Do mock. Ah, esqueci agora aqui, eu acabei vacilando aqui, né? Mas ok. Ah, o use case aqui tá quebrando, né? Porque ainda não recebe o category. Então, vamos lá já resolver isso. A gente vai ter também aqui, né? O category. E category repository. Category repository.

**[01:03]** E aqui a gente coloca ele. Ok. Perfeito. Vamos ver aqui se agora tá passando. Tem mais um aqui, né? Ah, não contém ainda o nosso category id, a gente vai lá colocar ele. Mesma coisa. E aqui categories. Categories id. Ok. Então, em tese, ao menos rodar agora é pra rodar. Só que ele não vai executar nada porque a gente já não colocou ali a parte da implementação ali pra quando passar a category id executar.

**[01:48]** Então, vamos ver. Vem aqui. Realmente, né? Tá quebrando aqui. Porém, foi diferente o que chegou. Então, vamos lá. Vamos corrigir isso. Update vídeo. A gente tem Validation and Add Relations. Esse cara aqui, a gente adiciona mais um cara. E na verdade, faltou um pequeno carinha aqui, né? Por quê? Lá no Create a gente não precisava. Mas agora, se passou na validação, a gente precisa vir aqui no vídeo. Remove all genres. Aqui nos genres, antes da gente caracterizar os genres. E também, a mesma coisa com o category. Se passa na validação, a gente também precisa remover. Mas vamos primeiro...

**[02:34]** Vamos por parte de categories. Count. Ok. Se tiver mais de zero. E na verdade... Vamos assim por enquanto. Na verdade, eu vou até tirar esse... Esse carinha daqui também. Que a gente vai fazer alguns outros testes depois. Na verdade, esse aqui já pode até vir, sim. Vamos colocar ele aqui também. Vídeo. Remove all category. Input category IDs. Count. Ok. Await. Validate category IDs. Aqui na Validate. Categories IDs. Input. Cancelation of token.

**[03:21]** Remove all category. Ok. Então, removeu essa categoria. Na verdade, esse teste ficou... Vamos ver se a gente consegue. Remove all categories. E genres IDs. Aqui vai ser categoria IDs. Categoria IDs. Selecione para cada um. Add category. E aí a gente tem o Validate. Categories IDs aqui. Que esse cara não existe ainda. E a gente vai criar ele aqui agora. Vai ser um private. Async. Vai se tornar uma task void ali.

**[04:08]** Validate all categories. E aí daqui pra baixo a gente pode... Fazer bem parecido aqui. E vai ser o Input. Um Cancellation Token. Beleza. Persistent IDs. Beleza. E aqui é o Category. Category. Categories também. Not found. Vou vir aqui em Categories. Ok.

**[04:58]** The related categories. IDs not found. E aí a gente manda os not found. Bom. É aqui beleza. Vamos ver se agora vai passar bonitinho. Vamos jogar esse cara. Belezinha. Passando. É o que a gente precisava mesmo. Bom, na próxima aula a gente pega ali. E só faz aquela validação também. E dá Exception. Poxa. E a hora que eu passar um Category que não existe. Um ID de categoria que não existe. Tem que me dar o Exception. Na próxima aula a gente vai fazer essa validação aí.

**[05:43]** Beleza. Muito obrigado por estar comigo nesta aula. E até a próxima. Valeu. Abração.

---

← [Testando o UpdateVideo recebendo relacionamentos com categorias](../m16-videos-use-cases/f336-m16-a81-testando-o-updatevideo-recebendo-relacionamentos.md) · [Testando o caso de id de categoria inválido](../m16-videos-use-cases/f336-m16-a83-testando-o-caso-de-id-de-categoria-invalido.md) →
