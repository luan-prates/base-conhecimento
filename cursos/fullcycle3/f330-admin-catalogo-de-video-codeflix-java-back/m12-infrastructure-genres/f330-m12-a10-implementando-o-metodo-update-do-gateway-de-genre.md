---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 10
titulo: "Implementando o método update do gateway de genre"
duracao: "07:52"
status: parcial
conteudo_id: 8797
video_id: "7026dd9f-96a0-4adc-8af4-193c6acb4f67"
temas: []
---

# Implementando o método update do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Testes integrados do método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a09-testes-integrados-do-metodo-update-do-gateway-de.md) · [Testes integrados do método deletebyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a11-testes-integrados-do-metodo-deletebyid-do-gateway.md) →

## Transcrição

> A legenda da plataforma termina em 05:04 de 07:52. O restante está pendente.

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o método UPDATE do nosso MySQL Gateway. Então, basicamente, essa aula é uma mão com chupeta. Por quê? Porque a gente já tem o método SAVE aqui, a gente já tem o método SAVE no CREATE. A gente basicamente vai chamar o método SAVE aqui no UPDATE também. Então é simplesmente assim, e ele já vai estar implementado. Então agora vamos voltar na nossa classe do Gateway mesmo e vamos executar todos os testes dessa classe para ver se tudo está passando conforme deveria, se o método UPDATE está funcionando conforme deveria. Opa, dois falharam, o ENCALLS INACTIVATION e o ACTIVATION. Vamos ver o porquê que eles falharam aqui.

**[00:49]** EXPECTED NOT NULL, vamos ver aqui, e ele veio nulo. Então, calma aí, esse aqui... Ah, claro, porque não é o AGENRA aqui, é o ACTUAL GENERA, bacana. E o mesmo provavelmente aconteceu aqui, o ACTUAL GENERA, bacana. Vamos executar todos os testes de novo. Opa, calma aí, vamos ver agora se em algum outro lugar... EXPECTED NULL BUT WAS, vamos ver aqui então.

**[01:35]** Cadê? Vamos pegar a stack 3, como está com muito zoom, está meio difícil de enxergar. ASSERT EQUALS, DELETED AT AGENRA COM O PERSISTED AT. Ah, claro, esse cara aqui não pode ser EQUALS mesmo. Vamos ver isso aqui de baixo, também provavelmente é a mesma coisa, porque não tem como ele ser EQUALS. Uma vez que eu alterei essa propriedade ativando e inativando, e esse cara aqui... BUT WAS... Esse cara aqui, talvez a ordem mudou? Espera aí, vamos ver. EXPECTED, vamos copiar esses dois caras e colocar em um lugar onde fica mais fácil para a gente enxergar.

**[02:23]** Vamos pôr ele aqui embaixo. Então ele estava falando que ele estava esperando esse cara... É, ele só inverteu a ordem, tá vendo gente? Ele só inverteu a ordem, então vamos corrigir aqui. EXPECTED CATEGORIES E ACTUAL CATEGORIES, vamos ver como é que a gente está passando. FILMES.GETID SERIES.GETID Bacana, filmes e séries. E ele só inverteu a ordem aqui, mas ok, o que a gente pode fazer?

**[03:08]** A gente pode ACERT EQUALS, vamos ver se tem um ACERT aqui. E é ESPERT ACERT SERABLE EQUALS Talvez esse cara seja o ideal, vamos ver aqui, executar todos os testes novamente. Show de bola, agora todos os testes passaram, vamos executar mais uma vez para garantir que não tenha alguma intermitência. Ó, gerou uma intermitência. WHEN CAUSE UPDATE, WITH CATEGORIES, ITERABLE CONTAIN DIFFERENT, INDEX 0.

**[03:53]** É, então esse cara não está fazendo o sort como a gente gostaria, mas vamos ver se tem algum que... ITERABLE EQUALS, vamos ver se tem algum aqui que... Ele não verifica. É, não tem, mas vamos fazer o seguinte, a gente pode fazer um sort aqui. Opa, tem que fazer o sort antes, então STRING.SORTED CATEGORY ID .getValue.toList Deixa eu só ver.

**[04:50]** Ah, na verdade, para a gente não fazer aqui, vamos fazer o seguinte, vamos criar um método helper, então SORTED SKIP, SKIP, SKIP

---

← [Testes integrados do método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a09-testes-integrados-do-metodo-update-do-gateway-de.md) · [Testes integrados do método deletebyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a11-testes-integrados-do-metodo-deletebyid-do-gateway.md) →
