---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Base de segurança em containers e imagens"
aula: 2
titulo: "Princípio do mínimo privilégio"
duracao: "03:01"
status: transcrita
conteudo_id: 16644
video_id: "f5d98593-0f95-4a66-aea5-8e87bf332db5"
temas: []
---

# Princípio do mínimo privilégio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Base de segurança em containers e imagens](f405-m06-base-de-seguranca-em-containers-e.md)

← [Introdução a segurança de containers e imagens](../m06-base-de-seguranca-em-containers-e/f405-m06-a01-introducao-a-seguranca-de-containers-e-imagens.md) · [Relação de containers com o kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a03-relacao-de-containers-com-o-kernel-do-linux.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o princípio do mínimo privilégio, que é um princípio muito conhecido na área de tecnologia, principalmente na área de infraestrutura. Para quem mexe com redes ou montagens de servidores, esse princípio aqui é básico. E também ele é basilar para montagens de imagens e execução de containers. Nós devemos sempre seguir esse princípio. Mas não para somente por aqui. Você pode aplicá-lo em outras áreas de TI também. A área de desenvolvimento é um exemplo. Na hora que você está criando sua autorização para o seu software, Você priva tudo e só permite o que é necessário? Se não, você está dificultando a manutenção, deixando com que mais perfis de usuários acessem coisas que você nem tem ideia que está acessível. Então, vamos pensar num cenário em que eu tenha uma imagem com o usuário root. Então, eu teria todas essas portas em aberto, porque eu não tenho limitações.

**[01:01]** Se você fosse fazer uma privação, você teria que, a cada ação do usuário, ver se aquela porta aberta, de fato, ele pode passar por aquela porta, acessar um arquivo, acessar uma pasta, executar alguma coisa. Isso é muito difícil. Agora, se eu trabalho com um usuário não root, Logo de cara, uma série de portas vão estar fechadas, uma série de privilégios vão ser cortados. Eu não vou poder acessar determinadas pastas, executar determinadas coisas. interferir ali na base do container. Vou ter acesso apenas a uma execução do software que está embutido ali dentro do container. Então, quando eu privo tudo e só permito o que é necessário, eu estou trabalhando justamente com esse princípio do mínimo privilégio. A ideia é você, de cara, fecha todas as portas e só libera o que é necessário. Se o usuário ver que a porta está aberta, não preciso de checagem. Já é algo que está liberado para ele.

**[02:04]** Imagina que você está chegando em uma casa, aquele trajeto de portas ali é o único que está aberto, então significa que você está liberado. Não adianta nem chegar nas outras portas, você já está privado. Então, use esse princípio sempre para você poder montar as suas imagens e rodar containers. Nós vamos ver isso ao longo das aulas. Mas, logo de cara, usar um usuário non-root é a primeira regra de ouro que a gente deve ter para aumentar a segurança dos containers e também das imagens, porque se você tem um usuário non-root ali dentro, já da montagem da imagem, você tem mais segurança privando, o que pode acontecer, nós falamos sobre isso no capítulo anterior. Mas também veja esse princípio, não é foco do curso, mas princípio do minimum privilege aplicado à programação. Isso vai te ajudar muito a melhorar o seu software.

---

← [Introdução a segurança de containers e imagens](../m06-base-de-seguranca-em-containers-e/f405-m06-a01-introducao-a-seguranca-de-containers-e-imagens.md) · [Relação de containers com o kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a03-relacao-de-containers-com-o-kernel-do-linux.md) →
