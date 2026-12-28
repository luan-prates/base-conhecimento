---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 1
titulo: "Boas-vindas ao módulo de autenticação e autorização com keycloak"
duracao: "01:01"
status: transcrita
conteudo_id: 11980
video_id: "3243815a-ccde-4916-9127-e9b779d9e21a"
temas: []
---

# Boas-vindas ao módulo de autenticação e autorização com keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Criar gráficos dos logs no kinaba](../m18-elk-elastic-search/f339-m18-a04-criar-graficos-dos-logs-no-kinaba.md) · [Subir os containers do keycloak](../m19-keycloak/f339-m19-a02-subir-os-containers-do-keycloak.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo, seja muito bem-vinda a mais um capítulo. Agora a gente vai falar sobre autenticação e autorização utilizando o famoso Key Cloak. Nesse capítulo a gente vai trabalhar justamente com isso. Então a gente vai vir do zero, desde subir o conteúdo do Key Cloak, desde criar um client, criar um role, criar um usuário, atribuir o usuário a um papel, fazer a autenticação, autorização, tanto isso, todas as configurações no Key Cloak, no painel dele e também especialmente no nosso back-end para garantir que o usuário que realmente tem aquela permissão vai trabalhar com isso. Outro ponto importante também que o Key Cloak permite trabalhar, quando ele utiliza o OAuth2 a gente evita dupla latência. Ou seja, uma vez que o usuário autenticou, não precisa o tempo todo bater no nosso Key Cloak simplesmente para verificar se aquele token é válido.

**[00:48]** O próprio client, ou seja, o próprio microserviço que vai utilizar o OAuth2 ali, ele vai conseguir já validar aquele token através de uma chave pública. Com toda essa dinâmica, a gente vai ver a partir de agora. É isso aí e bora continuar.

---

← [Criar gráficos dos logs no kinaba](../m18-elk-elastic-search/f339-m18-a04-criar-graficos-dos-logs-no-kinaba.md) · [Subir os containers do keycloak](../m19-keycloak/f339-m19-a02-subir-os-containers-do-keycloak.md) →
