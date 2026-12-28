---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 2
titulo: "Criando o teste de integração do repositório de vídeo"
duracao: "03:47"
status: transcrita
conteudo_id: 8832
video_id: "b0ec4099-6506-4e40-b8bf-067b8e082315"
temas: []
---

# Criando o teste de integração do repositório de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Boas-vindas ao módulo de repositórios do video](../m28-repositorio-de-video/f338-m28-a01-boas-vindas-ao-modulo-de-repositorios-do-video.md) · [Teste de integração e implementar o método de inserir do repositório](../m28-repositorio-de-video/f338-m28-a03-teste-de-integracao-e-implementar-o-metodo-de.md) →

## Transcrição

**[00:00]** então a primeira coisa que a gente precisa fazer é criar o nosso teste de integração. Os nossos testes de integração estão ficando de testes, dentro de features, dentro de app que é mais ou menos o diretório, não mais ou menos, mas a estrutura diretória está ficando, e depositórios. Então a gente vai colocar exatamente na mesma estrutura. Eu vou criar aqui com o artisan, poderia criar a partir de algum outro, não teria problema, dando ctrl-c, ctrl-v. PHP, artisan, make, dois pontos, teste. Aqui eu vou criar o nosso agora vídeo, e a mesma estrutura que a gente fez aqui. Eloquent, repositor, teste. Não esqueça do sufixo testes, senão não vai rodar os testes nele. E qual que é o diretório que a gente colocou? Dentro de app, dentro de repositórios, dentro de eloquent.

**[00:56]** Vamos ver se eu fiz certinho. Certinho. Ftg é a primeira. Maravilha. E beleza. Então aqui eu vou seguir a mesma estrutura de teste que a gente fez no outro pelo menos por enquanto. Vou criar aqui o nosso setup, protected, function, set up, parent setup. E o que a gente vai fazer? Vou criar aqui o nosso atributo, protegido, que vai ser justamente o repositório. E aqui então eu pego o repositório, faço dis, repositório, recebe nil, vídeo, eloquent, repositório.

**[01:49]** Aqui no construtor ele precisa do model, então eu faço um nil, model, lembrando que a gente apoiou o nosso model aqui. Não importou o model, importou o model no próprio repositório. Deixa eu colocar nil, vídeo. Esse vídeo é um model. A gente precisa passar no construtor do repositório esse cara, e aqui eu coloco um smodel. Perfeito. Não muda nada pra gente, mas só pra ter. Agora que a gente tem a instância do repositório. E o primeiro teste que a gente pode fazer é verificar se esse cara realmente implementou a interface vídeo-repositório-interface. É um ponto importante. Embora a gente já saiba que fez isso, mas é importante a gente garantir no teste isso. Aqui ó, teste, implements, interface.

**[02:39]** Então, pra fazer esse teste, agora a gente faz simplesmente um dis, assert, instance of, e eu vou verificar se implementou, no caso a interface, vídeo-repositório-interface. E eu vou verificar se isso aqui é uma instância do nosso vídeo-repositório-interface. Isso é nada mais. Já vamos dar o teste aqui, já tem que passar porque esse cara sim, ele implementou o nosso vídeo-repositório-interface, então vai passar. Assume o espectro. Ctrl-Alt-F e passou. Se tem algum alerte aqui, vai ser esse terminal, que aí eu abro de novo pra ver se não tem histórico de outros testes. Ctrl-Alt-F, tá passando bonitinho.

**[03:31]** Então é exatamente o que a gente precisa. A partir de agora a gente já tem a estrutura inicial pra fazer os nossos testes do repositório de vídeo. A primeira coisa que a gente precisa verificar é se ele implementou a interface, então a gente já garante que tem todos os métodos que precisa pra fazer as operações de vídeo. Então é isso aí e bora pra nossa próxima aula.

---

← [Boas-vindas ao módulo de repositórios do video](../m28-repositorio-de-video/f338-m28-a01-boas-vindas-ao-modulo-de-repositorios-do-video.md) · [Teste de integração e implementar o método de inserir do repositório](../m28-repositorio-de-video/f338-m28-a03-teste-de-integracao-e-implementar-o-metodo-de.md) →
