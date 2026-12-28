---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 21
titulo: "Testes integrados do método deletebyid do gateway de video"
duracao: "03:50"
status: transcrita
conteudo_id: 9909
video_id: "ffa4e21e-ecdb-4c25-a60b-e082035a338e"
temas: []
---

# Testes integrados do método deletebyid do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Testes integrados do metodo update do gateway de video](../m24-infrastructure-de-video/f330-m24-a20-testes-integrados-do-metodo-update-do-gateway-de.md) · [Attribute converter customizado para o rating](../m24-infrastructure-de-video/f330-m24-a22-attribute-converter-customizado-para-o-rating.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais um vídeo e na aula de hoje a gente vai fazer o teste integrado do método DELETEBAD, né, um métodozinho simples. Então bora lá, eu vou fazer o seguinte, eu vou copiar esse método aqui só pra o comecinho dele, o comecinho dele vai ser bastante útil pra gente. Delete, delete, a gente não precisa do transactional, given a valid video when calls DELETE BY ID should delete it, given a valid video ID, inclusive. Então, beleza, aqui a gente está criando o vídeo, disso aqui tudo não vamos precisar, vai inovar ANAID igual a AVIDEO.GETID, a gente vai chamar aqui o DELETE BY ID, ANAID, e ele é void, não precisamos disso, não precisamos de nada disso, o que a gente vai precisar é, diz, videorepository.count, acerte, vamos usar acerte="1", então a gente vai garantir que tem um cara no banco, e depois a gente vai fazer um count e garantir que tem zero fulaninhos no banco, bacana.

**[01:34]** E aí, além disso, na verdade só com esse cara já garante pra gente, mas além disso a gente pode fazer um outro teste, que é given an invalid video ID, então vamos passar aqui um VIDEO ID UNIQUE, e aí ao deletar deve continuar com um único registro no banco porque ele, em tese, não vai deletar nada. Então, bora rodar os testes, eu rodei tudo, vamos ver se os dois passam juntos, esse cara aqui ele gerou um statement, opa, VALUE TOO LONG, ele tentou inserir AGE 10 e o nosso VARCHAR é de apenas 5, então esse cara tem 6 por conta do UNDERLINE.

**[02:37]** Esse é um ponto bem interessante que eu vou ensinar vocês a tratar isso na próxima aula pra gente persistir não mais o enum, como enumerated, como a gente fez assim, e sim o VALUE FROM interno dele, a gente vai persistir o valor interno igual vai pro client e a gente converte pro enum, da mesma forma que chega do client aquele valor 10, 8, LIVRE, L, a gente vai persistir esse cara também, e não usando o enum, e eu vou mostrar pra vocês na próxima aula, mas só pra garantir que esse teste está passando, eu vou passar aqui um RATING SIMPLES DE LIVRE, ou esse aqui mesmo, que é menor que 5 caracteres, só pra vocês verem passando, dá pra ver que vai funcionar normalmente, e aí eu vou voltar ele pra essa forma, a gente nem precisa dessa variável, e aí na próxima aula a gente faz essa correção pra persistir o valor de fato e não o enum com o enumerated, uma outra coisa bem legal pra vocês aprenderem.

**[03:45]** Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do metodo update do gateway de video](../m24-infrastructure-de-video/f330-m24-a20-testes-integrados-do-metodo-update-do-gateway-de.md) · [Attribute converter customizado para o rating](../m24-infrastructure-de-video/f330-m24-a22-attribute-converter-customizado-para-o-rating.md) →
