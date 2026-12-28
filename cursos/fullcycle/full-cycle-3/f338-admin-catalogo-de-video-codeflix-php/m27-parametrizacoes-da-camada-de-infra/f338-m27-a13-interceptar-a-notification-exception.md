---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 13
titulo: "Interceptar a notification exception"
duracao: "02:23"
status: transcrita
conteudo_id: 8830
video_id: "46b52e75-6f79-4755-ae3f-ce505a0e536f"
temas: []
---

# Interceptar a notification exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Criar factory de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a12-criar-factory-de-video.md) · [Boas-vindas ao módulo de repositórios do video](../m28-repositorio-de-video/f338-m28-a01-boas-vindas-ao-modulo-de-repositorios-do-video.md) →

## Transcrição

**[00:00]** Continuando o nosso processo de parametrização, o que ainda falta fazer para parametrizar, para descer para níveis mais técnicos de assuntos específicos por exemplo, trabalhar com o AppDimitir, o upload de arquivos, criar o nosso repositório a implementação real dele. A gente tem mais alguns pontozinhos, um deles é justamente isso aqui, veja que o nosso entidade de vídeo, ela estoura, eu trabalho com notification pattern, essa notification é chamada notification exception, só que a gente não interceptou ela em lugar nenhum, é a única notification, ou seja, a única exception do domínio que a gente não interceptou ela, é importante interceptar ela. Onde a gente está fazendo isso? Lá dentro de app, e dentro de exceptions, vamos aqui exceptions, render, cada framework tem sua estrutura às vezes a gente confunde por conta de vários, aqui dentro de render, a gente vai então fazer essa interceptação, então aqui nós vamos interceptar, exatamente como a gente fez aqui desse entity validation exception, posso duplicar isso ok, a gente vai pegar o nosso notification exception, então eu pego o nosso notification exception importo ele aqui, pego a mensagem de erro default, e eu posso deixar ele estourar com um erro de 500 mesmo na realidade, posso deixar ele estourar com um erro de 500, porque seria uma validação de domínio ou eu posso estourar com uma de 422, como o nosso response status, nós temos o 422 é exatamente a unprocessable entity, que é essa daqui, 422, beleza, então a gente interceptou esse cara também

**[01:49]** por algum motivo não foi processado, ou seja, não passou pelas validações e aqui a gente mostra o erro no formato JSON, então está exatamente como precisa ser, passando o status de code, mensagem, etc. Poderia estourar um erro de 500? Poderia, porque se estourou um erro lá no nosso domínio já nem chega a ser um erro de validação em si, ou seja, porque alguma coisa no nosso domínio está errada então, isso daqui, se eu for estourar com um erro de 500, ok também, deixar comentado para servir essa referência

---

← [Criar factory de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a12-criar-factory-de-video.md) · [Boas-vindas ao módulo de repositórios do video](../m28-repositorio-de-video/f338-m28-a01-boas-vindas-ao-modulo-de-repositorios-do-video.md) →
