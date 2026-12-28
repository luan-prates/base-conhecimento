---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 4
titulo: "Verificando erros de tipagem com tsc noEmit"
duracao: "01:51"
status: transcrita
conteudo_id: 11615
video_id: "0c1ca150-cdd9-4cb4-a306-ca5436cadfa7"
temas: []
---

# Verificando erros de tipagem com tsc noEmit

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Reconfigurando SWC e Jest](../m10-integracao-com-nest-js/f344-m10-a03-reconfigurando-swc-e-jest.md) · [Sobre o registro de servicos no Nest.js](../m10-integracao-com-nest-js/f344-m10-a05-sobre-o-registro-de-servicos-no-nest-js.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos essa saga aqui no nosso CodeFlix, nosso admin do catálogo. Agora, nós vamos rodar ali, pelo menos, um test-c no Emit, só para ver se tem algum erro de tipagem, de TypeScript, antes da gente continuar. Os testes foram essenciais para poder ver se está tudo ok ali. Vocês viram no final da última aula que o Chance não tinha sido instalado. E a gente só iria ver isso depois de muito tempo no projeto, causando um monte de estresse, porque o que não está funcionando? Os testes garantiram ali o funcionamento do software, porque a gente tem os erros, a gente vai rodando até acertar tudo. Então, bora verificar aqui a questão de tipos. Aqui em Problems, do VS Code, a gente consegue ver, apesar de ele não ter mostrado nada, que às vezes ele não mostra, a gente vai rodar aqui o npx test-c no Emit, para ver se tem algum errinho.

**[00:59]** Não tem nenhum erro. Então, está tudo ok. Os nossos testes também estão todos passando. Olha o meu comando que não está passando. Nossos testes estão todos passando. Não teve nem mudança em relação à última aula. Forcei aqui a execução novamente. Já temos 111 testes, 24 switches. Gastou um segundo e setecentos milésimos. Então, a pasta core já está ok. A gente vai deixar esses arquivos aqui na raiz. E, a partir de agora, é fazer a integração para que a gente comece a usar esse core como um módulo nestjs, porque tudo é um módulo que tem que ficar registrado na nossa aplicação.

**[01:48]** Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Reconfigurando SWC e Jest](../m10-integracao-com-nest-js/f344-m10-a03-reconfigurando-swc-e-jest.md) · [Sobre o registro de servicos no Nest.js](../m10-integracao-com-nest-js/f344-m10-a05-sobre-o-registro-de-servicos-no-nest-js.md) →
