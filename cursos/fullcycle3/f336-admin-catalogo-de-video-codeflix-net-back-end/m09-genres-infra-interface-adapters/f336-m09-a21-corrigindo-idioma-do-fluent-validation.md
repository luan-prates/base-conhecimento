---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 21
titulo: "Corrigindo idioma do fluent validation"
duracao: "02:48"
status: transcrita
conteudo_id: 8509
video_id: "eaa8d8ce-ad78-4ec0-a72e-630a3c516800"
temas: []
---

# Corrigindo idioma do fluent validation

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando a busca textual do search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a20-implementando-a-busca-textual-do-search-no.md) · [Teste da busca ordenada do Search do Genre Repository](../m09-genres-infra-interface-adapters/f336-m09-a22-teste-da-busca-ordenada-do-search-do-genre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E antes da gente dar prosseguimento aos nossos testes do nosso General Repository, a gente vai primeiro verificar um pequeno probleminha. Na minha máquina, após eu atualizar aqui o meu Visual Studio, aconteceu esse problema aqui nesses dois testes. E são dois testes que a gente usou ali de validação, usou a client validation. E o que que é o erro aqui? Se eu vir aqui, ele esperava que a mensagem fosse ID must not be empty, porém o que veio foi ID deve ser informada, ou seja, ele traduziu a mensagem de uso da client validation. E acredito que foi pela atualização do Visual Studio que ele acabou passando para o meu teste a linguagem da minha máquina, e a gente não quer isso.

**[00:49]** Então o que que a gente vai fazer aqui? A gente vai vir aqui no teste e vai colocar essa linha aqui. Validator options, que vem lá do client validation. Validator options, ok, global, language manager, enable, falso. Porque aí ele vai manter a mensagem em inglês, que é o default dele, que é o que a gente quer de fato, manter a mensagem em inglês. E eu vou também fazer isso no outro teste, no don't validate when empty-gid. Aqui também, opa, don't validate when empty-gid, isso mesmo. E aqui eu passo também. Ok, trago esse carinha. E agora vamos rodar todos para ver.

**[01:34]** Rodar todos os testes, tá lembrando? O container do nosso teste que está rodando também, para o teste de integração, então tá tudo belezinha. Vamos ver. Deixa ele rodar. Ok, os nossos testes de end-to-end passaram, testes de integração também e testes de identidade também. Todos passaram aqui, realmente. Aquele probleminha da linguagem, na minha máquina, deu problema porque a minha máquina está em português. O código ali, a mensagem, eu esperava que fosse em inglês. E aí acabou que, como o Visual Studio, pelo que me parece, essa nova versão passa para o teste de manter a linguagem que está corrente na máquina, e aí acaba que o teste trouxe a mensagem em português, o don't validate when empty-gid tem a mensagem em português também, e não é o que a gente queria.

**[02:27]** Mas agora ficou certinho aí, beleza? Se para você também estiver ocorrendo esse problema, já resolve. Se não estiver ocorrendo, já coloca também, porque provavelmente vai ocorrer em algum momento. Beleza? Bom, obrigado então, nessa aula era só para isso, para a gente ajeitar esse ponto aí. E até a próxima aula, para a gente continuar com os nossos testes ali no Gemma repository. Beleza? Obrigado por estar comigo aí. Até a próxima aula. Valeu!

---

← [Implementando a busca textual do search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a20-implementando-a-busca-textual-do-search-no.md) · [Teste da busca ordenada do Search do Genre Repository](../m09-genres-infra-interface-adapters/f336-m09-a22-teste-da-busca-ordenada-do-search-do-genre.md) →
