---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Apresenção e configuração do ambiente"
aula: 4
titulo: "O ambiente de desenvolvimento"
duracao: "04:18"
status: transcrita
conteudo_id: 10786
video_id: "3535f221-85f0-48f5-90ab-bf1a533ffc88"
temas: []
---

# O ambiente de desenvolvimento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Apresenção e configuração do ambiente](f334-m01-apresencao-e-configuracao-do-ambiente.md)

← [Mais detalhes do microservice catalogo de videos](../m01-apresencao-e-configuracao-do-ambiente/f334-m01-a03-mais-detalhes-do-microservice-catalogo-de-videos.md) · [Código-fonte](../m02-codigo-fonte/f334-m02-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo a mais uma aula. E na aula de hoje eu vou pincelar rapidamente sobre o ambiente de desenvolvimento que eu espero que você tenha aí, que você configure com coisas bem necessárias. Então, vamos lá. Primeira delas, WSL2. No caso aqui eu estou usando Linux, estou usando Pop! OS. Se você está usando Windows, que na maioria dos casos, recomendo que você utilize o WSL2. Ele funciona muito bem. E a gente tem aqui um repositório, WSL2 Docker Kickstart, criado pelo nosso querido Argentina Luiz, que explica passo a passo de como configurar o WSL2, facinho.

**[00:48]** Só seguir aí, e aí você vai ter o subsistema Linux para quem quer ficar no Windows. Depois disso, o SDK Man, ele é o gerenciador de JDKs do nosso computador. Com ele a gente pode ter mais de uma JDK baixada e gerenciar facilmente qual a gente quer usar. Então, quer usar 17, quer usar 1.8, quer usar 21, então ele permite isso. É só entrar aqui no site e seguir esses comandinhos que ele explica, e vale ressaltar que ele fala que é necessário ter o bash, zip, unzip, curl, tar e gzip também no seu binário.

**[01:38]** Então, se por algum motivo o seu sistema não tem esses caras, você vai precisar instalá-los. Normalmente, acho que zip, unzip, tar, se não me engano, não tem no WSL padrão. Você precisa instalar. Fica atento com isso. Mas ele vai dar o erro e você instala depois. Então, você executa os comandinhos. Primeiro você faz o curl para baixar o SH, depois você instala o SH. Ele baixa o SH e já passa para o bash. O bash já vai instalar para a gente. Ele fala, faz o search, oficializa que esse documento mudou, você vai executar esse comando, e aí você vai executar um comando sdk list java, por exemplo, e ele vai te listar os javas porque ele já vai estar funcionando.

**[02:30]** Então, aqui no caso, eu instalei o java 17.02, mas agora esse 17.02 já está deprecado, quer dizer, não é que está deprecado, mas já tem uma mais recente, se não me engano está na 06, 07, talvez já mais recente, e instale. E aí você vai ver depois um comandinho java-v, não funcionou, depois que você der reboot, beleza, aí funciona. Nosso amigo também, IntelJ, eu estou usando o IntelJ Community Edition mesmo, se você se matriculou, você comprou, obviamente, o curso Full Cycle, então você ganhou, se não me engano, da JetBrains, um ano, acho que a gente ganha.

**[03:19]** Se não, Community Edition mesmo, eu utilizo o Community Edition, não tem problema algum, é só você ir lá, baixar o executável, next, next, next, e instalar na sua máquina. E recomendo também, depois que você instalar, é super importante você configurar sempre a JDK, configura a JDK para 17, configura o Gradle Build para 17 ou para a SDK do projeto, que normalmente a gente faz. Bom, depois disso você vai precisar de Docker, instale o Docker, tanto o Docker Desktop já funciona bem, porque é para uso de estudo, e é só você entrar também no site do Docker e baixar o executável, super simples, não tem muito segredo, e estamos prontos para partir.

**[04:14]** Então é isso, espero que vocês tenham gostado, vejo você no próximo vídeo.

---

← [Mais detalhes do microservice catalogo de videos](../m01-apresencao-e-configuracao-do-ambiente/f334-m01-a03-mais-detalhes-do-microservice-catalogo-de-videos.md) · [Código-fonte](../m02-codigo-fonte/f334-m02-a01-codigo-fonte.md) →
