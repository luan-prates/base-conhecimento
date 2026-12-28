---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Introdução"
aula: 1
titulo: "Boas vindas"
duracao: "01:23"
status: transcrita
conteudo_id: 12753
video_id: "cd7a76b6-1d95-4e52-9e1a-e91504e4862f"
temas: []
---

# Boas vindas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Introdução](f340-m01-introducao.md)

[Como vai funcionar](../m01-introducao/f340-m01-a02-como-vai-funcionar.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo, seja muito bem-vinda, meu nome é Carlos Ferreira e é com muito orgulho que eu quero gravar mais esse módulo para o projeto da Full Cycle 3. Então o que que a gente vai fazer? A gente vai focar agora neste daqui ó, que é justamente o micro-serviço de gerenciamento de assinatura. Onde a gente vai trabalhar, onde a gente vai gerenciar os usuários, a gente vai gerenciar os planos, as assinaturas, tudo isso e muito mais. O ponto importante é que ele tem uma relação muito forte com o KeyCloak, porque a gente vai ter usuários nesse nosso micro-serviço, a gente vai vincular esses usuários no KeyCloak, nós vamos controlar isso, controlar tanto o usuário quanto as permissões dele, no sentido de saber se o usuário está liberado ou não para acessar os demais micro-serviços. Então por exemplo, a gente cadastrou um usuário agora, sincronizando o KeyCloak, a gente tem que liberar ou não esse usuário para ele conseguir acessar os demais micro-serviços apenas se ele tiver assinado o nosso plano, ou os planos, algum dos planos, enfim.

**[00:55]** O banco de dados nesse caso aqui vai ser o Postgres, então a gente vai fugir um pouco aqui dos demais micro-serviços, a gente utilizou o MySQL, agora a gente vai utilizar o Postgres, é legal porque a dinâmica é diferente, a gente vai utilizar mais ferramentas, e veja que essa é a dinâmica, é um micro-serviço um pouco mais simples do que os demais, ele tem suas particularidades, especialmente essa conexão bem forte com o KeyCloak, mas já dá para dar uma dinâmica bem interessante e criar um projeto bem legal, prático, real para o dia a dia. Então é isso aí, e bora continuar.

---

[Como vai funcionar](../m01-introducao/f340-m01-a02-como-vai-funcionar.md) →
