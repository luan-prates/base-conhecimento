---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 8
titulo: "Criando exception personalizada do notification pattern"
duracao: "04:12"
status: transcrita
conteudo_id: 8363
video_id: "b315a614-a35d-4368-894c-cc2e3bafd54f"
temas: []
---

# Criando exception personalizada do notification pattern

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [Criando entidade abstrata](../m21-notification-pattern/f338-m21-a07-criando-entidade-abstrata.md) · [Acoplamento no domínio](../m21-notification-pattern/f338-m21-a09-acoplamento-no-dominio.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer agora? Eu vou criar uma notificação, ou seja, uma exception específica para o nosso pattern notification. E qual que é a ideia? Eu posso criar este carinha aqui, por exemplo, aqui a gente está utilizando o próprio entity validation exception. Não tem problema, já está funcionando, já está ok, testado no exception, tudo certinho. Mas, eu não quero que, por exemplo, eu não quero utilizar isso aqui, eu quero utilizar um notification exception para saber que é uma exception do meu notification. Então eu vou vir primeiramente no teste, vou mudar aqui, vou mostrar as validations, vou chamar até de teste exception. Porém aqui eu quero uma exception diferente, chamada, por exemplo, notification exception.

**[00:52]** Essa é bem gritante mesmo, uma exception de notificação para o nosso pattern notification. Então eu vou importar este cara, ele vai estar dentro. Agora eu entro no ponto também de questão estrutural. Eu posso deixar ele aqui dentro de exceptions, não tem problema. Mas eu também posso jogar ele aqui dentro de domain, dentro de notification. Tanto faz, o que importa aqui não é a estrutura de pastas, mas como que a gente relaciona os arquivos um com o outro, é isso que define os limites arquiteturais, é isso que define a estrutura bem gritante, é isso que o Uncle Bog bate tanto na tela do teu livro. Ou seja, ele prega bastante sobre essas questões de arquitetura gritante, sobre os conceitos de separação de camadas. Então beleza, eu vou deixá-lo aqui dentro de exception, mas saiba que pode ser dentro de exception, pode ser dentro de notification.

**[01:42]** Na verdade eu vou deixar dentro de notification, para ficar bem claro, que é uma exception de notification. Então dentro de domain, vou deixar dentro de notification, com o nome de notification exception. Aqui dentro de notification exception, eu crio a nossa notification exception, e aqui eu crio a nossa class exception. Primeiramente eu defino o namespace, coloco o namespace, vou definir aqui. O nome da class eu também vou definir aqui, notification exception, ela é extends exception. Notification exception, só isso e nada mais, beleza.

**[02:30]** Vou rodar aqui, tem que falhar, roda esse teste aqui, tem que falhar, porque não tem história de notification exception. Rodei, falhou, na realidade tem outros erros aqui, a class também, notification not found. Notification exception not found. Notification, o nome do arquivo, notification, tá certo. Vou deixar aqui o nome, a própria implementação dentro dos testes unitários. Então minha implementação foi o que? Ela tem que ficar aqui dentro. De core, de domain, jogar aqui pra dentro de notification, vou testar isso aqui.

**[03:17]** Tá lá, não vai mesmo. Rodei de novo, falhou, mas agora sim, porque tem história no exception diferente, foi o erro que eu esperava. E, aqui dentro então, eu vou instalar então, não um índice de validade exception, mas sim um notification exception. É a nova exception que a gente acabou de criar. Perfeito. Talvez eu esteja dando uma zoada, mas não tem erro, vamos ver. Rodei aqui de novo, e passou. Pra ter desencarrego de consciência, rodo todos os arquivos, ou seja, todos os testes do arquivo.

**[04:04]** Passou também. E pra ficar mais tranquilo ainda, eu rodo todos os testes. E, tudo lindo.

---

← [Criando entidade abstrata](../m21-notification-pattern/f338-m21-a07-criando-entidade-abstrata.md) · [Acoplamento no domínio](../m21-notification-pattern/f338-m21-a09-acoplamento-no-dominio.md) →
