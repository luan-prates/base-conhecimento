---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 9
titulo: "Criar testes de autenticação e2e"
duracao: "05:22"
status: transcrita
conteudo_id: 10010
video_id: "2621d659-1eae-42f2-b2a9-56a06ea18e9c"
temas: []
---

# Criar testes de autenticação e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Desabilitar middlewares nos testes e2e](../m38-keycloak/f338-m38-a08-desabilitar-middlewares-nos-testes-e2e.md) · [Boas-vindas ao módulo de ci](../m39-ci/f338-m39-a01-boas-vindas-ao-modulo-de-ci.md) →

## Transcrição

**[00:00]** E o que nós podemos fazer agora? Justamente um teste onde eu vou verificar o processo de autenticação. Onde eu vou verificar se realmente eu tento bater no endpointe do nosso API aqui. Nosso microserviço, ele realmente está garantindo que eu preciso estar autenticado? Exatamente, a gente vai fazer a partir de agora. Porque como a gente fez na última aula, lá a gente ignorou todo o processo de autenticação para não perder aquilo que já foi feito. Agora a gente vai fazer um processo ao contrário. Então o que a gente vai fazer? Eu vou criar essa classe manualmente mesmo. Então eu vou me guiar dentro de testes. Temos aqui nossos features e API. Então aqui eu vou criar um novo diretório chamado alph. E aqui eu vou chamar de alph-api-teste. Clico no namespace. O namespace é testes-feature-api-alph.

**[00:55]** Aqui é o nome da classe para não ter erro. Beleza, nós temos essa classe aqui para fazer os nossos testes. Então vamos pegar aqui de qualquer um. Vamos pegar aqui do mais simples, de categoria, por exemplo. Vou copiar aqui só para adiantar para a gente. Vou crescer o endpoint. O endpoint eu vou deixar definido na hora. Aí eu posso testar um por um. Testar o endpoint vídeo, API. Para verificar se todos os nossos endpoints realmente estão autenticados. Vou chamar então esse cara aqui de teste. Authentication. API vídeo.

**[01:42]** Vamos começar por categoria. Nosso endpoint aqui vai ser o mesmo que a gente tem aqui. Barra API e o nome do resource. Aqui no caso vai ser categoria. Eu vou tentar bater nesse endpoint aqui. Obviamente eu podia bater todos os endpoints. O que eu espero aqui? Que o status seja de FlatLens 1, de não autorizado. Eu podia até pegar aqui de response. Deixar fixo esse mesmo. Beleza. Peguei status code de forma de não podia fazer, mas está legal. Beleza? Então com isso eu estou garantindo que o status code deve ser FlatLens 1. Realmente tem que ser. Vou dar aqui os testes e passou. Maravilha.

**[02:29]** E ainda poder fazer essa mesma verificação aqui para todos. Todos os endpoints de categoria. Para testar que todos os endpoints realmente não estão funcionando. Então aqui eu poderia até simplificar. Fazer assim. Eu consigo fazer todos aqui de forma mais... Simples. Agora vou fazer um de categorias. Vou pegar agora o método onde eu passo um ID. Passando aqui um fake ID. Não importa o valor que eu estou passando aqui. Como estou testando o método show. Tem que dar 401 também. O próximo. Eu posso ir agora na reacção. Para... Criar uma nova categoria.

**[03:16]** Então post JSON. 401 também. Hora de update. E por último, delete. Foda aqui de novo. E maravilha. Então todas as nossas reações funcionaram. Eu poderia trabalhar novamente e criar aqui o provider. Para não ter que ficar passando isso aqui toda hora. Mas... Como é um processo que pode ser manual.

**[04:01]** A gente pode ter outros recursos nas nossas endpoints. Eles podem variar por motivos diferentes. Um dos princípios do SOLID. Então o que eu vou fazer? Eu vou criar para o nosso Janus. Simplesmente. Pro Janus. Está passando. Vamos agora. Criar as membros. CTRL ALT F.

**[04:48]** Passando também. E para finalizar. E vídeo. E voilá. Agora para testar todos. Vamos CTRL ALT L aqui. E vamos ver se todos continuam passando ainda. Acredito que vai estar. Pronto. Então todos os nossos testes continuam passando. E agora a gente fez inclusive o processo de autenticação. Onde eu valido que realmente está autenticado. Ou seja, realmente deu certo. Nosso processo de autenticação.

---

← [Desabilitar middlewares nos testes e2e](../m38-keycloak/f338-m38-a08-desabilitar-middlewares-nos-testes-e2e.md) · [Boas-vindas ao módulo de ci](../m39-ci/f338-m39-a01-boas-vindas-ao-modulo-de-ci.md) →
