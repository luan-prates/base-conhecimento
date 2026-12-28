---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 7
titulo: "Teste integração find by id not found"
duracao: "02:44"
status: transcrita
conteudo_id: 8837
video_id: "eb7d44e9-200c-41c3-a4a3-d340a59b7b76"
temas: []
---

# Teste integração find by id not found

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Validar consistência da entidade retornada do repositório item por item](../m28-repositorio-de-video/f338-m28-a06-validar-consistencia-da-entidade-retornada-do.md) · [Teste integração find by id](../m28-repositorio-de-video/f338-m28-a08-teste-integracao-find-by-id.md) →

## Transcrição

**[00:00]** Então agora o que nós podemos fazer? Fazer o nosso teste de find by ID, ou seja, onde eu vou tentar encontrar um vídeo pelo seu ID. É justamente esse cara daqui. Esse teste não se preocupe, depois a gente pode pensar uma forma de fatorar ele, testar outras variações, mas no geral ele já está atendendo bem. Então a gente já vai passar para esse daqui, que é o find by ID. Então o primeiro cenário é quando eu passo, por exemplo, um ID inválido. Então o repositório, nossa camada de repositório aqui, ela tem que estourar uma exception para falar que esse cara não foi encontrado. Vamos criar um teste para isso. Então o que a gente espera? E qual exception a gente espera?

**[00:55]** Eu posso inclusive validar aqui a mensagem também, conforme a gente já fez no nosso teste de integração, nosso teste unitário, na verdade. Então eu quero simplesmente verificar se vai retornar a nossa NotFoundException, se vai estourar essa exceção, caso eu passe um ID inválido. Então vamos testar isso. O que a gente passa para cá? Simplesmente o ID da entidade, eu vou passar um ID fake. Então pega o repositório, então diz repository, find by ID. Eu passo um string, vou passar aqui um fake value. E ele tem que estourar essa exceção, é o que eu espero. Vou rodar aqui, não vai passar, não tem que passar mesmo.

**[01:43]** E vamos aqui na nossa implementação validar isso. Então primeira coisa, eu vou verificar se encontrou esse cara. Ele está pegando de outros testes que a gente já fez. Então eu estou pegando o nosso banco do módulo, ou seja, pegando o registro do módulo, utilizando o metafind. Ou seja, já dentro do nosso próprio if, já que é um teste bem simples, ou seja, recupero de forma bem simples. Estou tentando recuperar o item pelo ID, se eu não encontrar a gente retorna um vídeo not found. Deu certo, a gente retorna o item. Vamos ver se vai estourar nossa exception.

**[02:40]** CTRL ALT R e voilá, passou.

---

← [Validar consistência da entidade retornada do repositório item por item](../m28-repositorio-de-video/f338-m28-a06-validar-consistencia-da-entidade-retornada-do.md) · [Teste integração find by id](../m28-repositorio-de-video/f338-m28-a08-teste-integracao-find-by-id.md) →
