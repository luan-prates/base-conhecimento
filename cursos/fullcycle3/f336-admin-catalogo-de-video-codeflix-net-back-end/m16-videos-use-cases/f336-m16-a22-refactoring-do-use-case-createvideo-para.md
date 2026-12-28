---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 22
titulo: "Refactoring do use case CreateVideo para facilitar a leitura"
duracao: "03:31"
status: transcrita
conteudo_id: 9840
video_id: "42905a36-f7df-4927-ba47-790aa90219c0"
temas: []
---

# Refactoring do use case CreateVideo para facilitar a leitura

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a21-implementando-a-validacao-dos-cast-members-no.md) · [Correção do Build do projeto de Infra](../m16-videos-use-cases/f336-m16-a23-correcao-do-build-do-projeto-de-infra.md) →

## Transcrição

**[00:00]** Opa! Pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda. Bom, antes de ir para os próximos passos aí, tem uma coisinha aqui legal para a gente fazer. É um refactoring, né? Eu deixei aqui mostrando, os testes estão passando, né? Só para a gente confirmar aí que após o refactoring, os testes ainda continuarão passando sem problemas. Está tudo passando aqui. Vamos fazer um pequeno refactoring, porque se a gente pega o nosso use case aqui, por exemplo, o Create Video... Cadê o vídeo? Aqui... Create Video, né? Se a gente pega ele aqui, a gente vai ver que ele ficou bem grande, né? O handle aqui, aí começa o Categories e ocupou umas 10 linhas, aí depois o Gems com umas 10 linhas e depois o Cache Members com umas 10 linhas. Então, o que a gente vai fazer? A gente vai extrair esses métodos e fazer o seguinte, extrair esses métodos em método de validação.

**[00:45]** Eu venho aqui, Ctrl, ponto, né? Extract Method. E aí vai ser Validate Categories Ids, ok? E aí eu vou validar os Ids das categorias. Mesma coisa aqui. Vou pegar esse cara aqui, extrair, extrair um método, que vai ser Validate Gems Ids. E esse cara também, né? Vou pegar ele, Extract Method, Validate Cache Members Ids. Bom, e assim a gente, bom, não ficou tão pequeno, mas pelo menos agora a gente consegue ler bem mais fácil aqui, né?

**[01:35]** Poxa, validei ali os Ids das categorias, depois validei os Ids dos Gems, validei também os Ids dos Cache Members, então inseri o vídeo e comentei e retornei. Fica bem mais fácil de ver, né? Do que toda essa validação acontecendo ali junto. Belezinha. Bom, aqui só para a gente ver se está tudo certo. Esse cara aqui, engraçado, né? Ele fez aqui uma, se eu vou lá para frente, vamos ver se os outros também. Estranho. Ok, a gente coloca aqui de volta. E aqui também a gente dá uma formatadinha melhor novamente. E esses carinhas aqui a gente deixa. Esse daqui acabou que é Categories, com C maiúsculo. Categories Ids. Perfeito, né? Validade de categorias Ids.

**[02:22]** Opa, esse aqui ficou minúsculo o nosso Validate. Validate de Gems Ids e Validate Cache Member Ids. Bom, isso aqui era só para fazer um pequeno refletor, só para ficar mais legal ali da gente ver. E era só para isso mesmo essa aula, só para a gente mostrar esse refletor para também não deixar o use case muito amontoado, um métodozão procedural. Legal, a gente usa os métodos, né? Os métodos estão aí para a gente conseguir abstrair e facilitar a leitura. Sei que valida, né? Se eu quiser ir no detalhe, vou lá ver como valida. Então só para garantir que continua tudo ocorrendo ok, a gente vai lá e roda todos os testes novamente. Se passar, tá ok, né? Aí a gente realmente fez um refactoring, né? Sem efeitos colaterais, que é o que é esperado de um refactoring, né?

**[03:09]** Perfeito, tudo passando. Refactoring feito. Ficou bem mais fácil de ler, bem melhor. Esses métodos gerados são privados e tem que ser mesmo. Sejam usados apenas aqui dentro. E belezinha, tudo certo então. Refactoring feito, era mais para trazer esse ponto. Beleza? Bom, muito obrigado por estar comigo e até a próxima aula. Valeu, abração.

---

← [Implementando a validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a21-implementando-a-validacao-dos-cast-members-no.md) · [Correção do Build do projeto de Infra](../m16-videos-use-cases/f336-m16-a23-correcao-do-build-do-projeto-de-infra.md) →
