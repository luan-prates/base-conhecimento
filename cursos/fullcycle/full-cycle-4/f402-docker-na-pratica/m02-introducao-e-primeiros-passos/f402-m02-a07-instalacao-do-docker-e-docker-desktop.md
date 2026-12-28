---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Introdução e primeiros passos"
aula: 7
titulo: "Instalação do Docker e Docker Desktop"
duracao: "03:22"
status: transcrita
conteudo_id: 14759
video_id: "21dfb32c-c8f5-4adf-89d4-5b41db3a399e"
temas: []
---

# Instalação do Docker e Docker Desktop

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Introdução e primeiros passos](f402-m02-introducao-e-primeiros-passos.md)

← [Docker Inc](../m02-introducao-e-primeiros-passos/f402-m02-a06-docker-inc.md) · [Instalando Docker no Windows com Luiz Carlos](../m02-introducao-e-primeiros-passos/f402-m02-a08-instalando-docker-no-windows-com-luiz-carlos.md) →

## Transcrição revisada pela plataforma

Agora quero falar um pouco sobre os processos de instalação do Docker no seu computador. É importante esclarecer como isso funciona. O grande ponto que precisamos lembrar é que o Docker foi projetado para Linux.

Se você utiliza Windows ou Mac, o Docker não funciona nativamente no seu computador. Isso significa que, para rodar o Docker no seu computador, você precisa de uma máquina virtual Linux. Isso mesmo, uma máquina virtual, como aquelas que mencionamos anteriormente, que consomem mais recursos computacionais. Não tem como evitar.

Então, em resumo, para rodar uma aplicação usando Mac ou Windows, é necessário criar uma máquina virtual Linux, instalar o Docker Community Edition nessa máquina virtual, instalar o Docker Client no seu computador e configurar para que, toda vez que você execute o Docker Client, ele faça chamadas para a máquina virtual executar os containers. Como você pode perceber, esse processo exige um esforço considerável e traz uma fricção relativamente alta.

No caso do Linux, não enfrentamos esse problema, já que o Docker roda nativamente. No entanto, a maioria das pessoas no mercado não utiliza Linux no dia a dia. Eu, por exemplo, apesar de ter sido usuário de Linux como desktop desde 2003 e de trabalhar intensamente com ele naquela época, hoje utilizo o Mac.

Agora, considerando todo o trabalho envolvido nesse processo, o que eu recomendo é a instalação do Docker Desktop. O Docker Desktop automatiza toda essa configuração, eliminando a complexidade. Ele também ajuda a gerenciar os containers no dia a dia. Vamos abordar essa ferramenta em mais detalhes em um capítulo específico.

Neste vídeo, o que eu quero destacar é que o Docker Desktop não é uma ferramenta gratuita; é um produto da Docker Inc. Porém, para uso pessoal, não há custo. Você pode utilizá-lo no seu computador sem pagar nada. O mesmo vale para empresas, desde que elas não faturem mais de 10 milhões de dólares ou tenham mais de 200 funcionários. Esses critérios podem variar dependendo do momento em que você está assistindo ao vídeo, mas, em algumas situações, mesmo empresas podem usar o Docker Desktop gratuitamente.

Na minha opinião, a melhor forma de rodar o Docker no dia a dia é instalando o Docker Desktop. O processo, na maioria das vezes, é bem simples, seguindo o padrão Next, Next, Next. Ainda assim, há algumas nuances específicas, especialmente no Windows, que merecem vídeos dedicados.

## Transcrição

**[00:00]** Bom, pessoal, agora eu quero falar um pouco aqui sobre processos de instalação do Docker no seu computador, tá? Porque eu preciso deixar claro algumas coisas de como que isso funciona, tá? Então, o grande ponto aqui que a gente sempre tem que lembrar é que o Docker, ele é algo feito para Linux, ok? Então, se eu tenho Windows, se eu tenho Mac, o Docker não funciona no seu computador por padrão. E o que isso significa? Significa que se você quiser rodar o Docker no seu computador, você precisa de uma máquina virtual Linux rodando. Uma máquina virtual mesmo, uma virtual machine, exatamente aquela que a gente falou que usa muito mais recurso computacional.

**[00:46]** Mas não tem pra onde fugir. Então, em tese, pra você rodar uma aplicação usando Mac ou Windows, você precisa criar uma máquina virtual Linux, fazer a instalação do Docker Community Edition, instalar o Docker Client no seu computador, fazer a configuração que toda vez que você rode o Docker Client no seu computador, fazer a configuração que toda vez que você rode o Docker Client, ele faça uma chamada para a máquina virtual executar os containers. Então, se você perceber, tem uma mão de obra aí e uma fricção relativamente alta para você fazer esse tipo de instalação, tá? Que no Linux a gente acaba não tendo esse problema porque o Docker já roda nativo no Linux. Mas provavelmente a maioria das pessoas no mercado não usam o Linux no dia a dia. Eu, por exemplo, não uso. Eu sou usuário de Linux, obviamente, sei lá, desde 2003, eu já trabalhava com o Linux no meu dia a dia como desktop.

**[01:38]** E o mundo era bem diferente, inclusive. Mas o grande ponto aqui é que hoje eu sou usuário de Mac. Então o que eu ia ter que fazer pra instalar tudo isso, tendo todo esse trabalho? Então, nesse caso, o que eu super recomendo é que você instale o Docker Desktop. O Docker Desktop vai fazer toda essa configuração pra você de forma automática, você nem vai sentir, e ele é uma ferramenta que também vai te ajudar a gerenciar seus containers no dia a dia e a gente vai ter um capítulo ali essencial só pra falar sobre ele, tá? Mas nesse vídeo aqui, em específico, o que eu quero trazer é que você entenda, tá? Que o Docker Desktop, ele não é uma ferramenta gratuita, é um produto da Docker Inc, mas você, pra uso pessoal, você não precisa pagar, tá. Você pode rodar e trabalhar com o Docker na sua máquina sem pagar nada.

**[02:28]** E a sua empresa também, desde que ela não fature acima de 10 milhões de dólares ou tenha mais de 200 funcionários. Depende muito do momento que você está assistindo esse vídeo. Esses números podem mudar. Mas o ponto é que mesmo em empresas, dependendo da situação, o Docker Desktop não é pago. Então, assim, na minha opinião, a melhor forma de você rodar o Docker Desktop no seu dia a dia é fazendo o quê? O Docker Desktop não. O Docker é instalando aí o Docker Desktop. Então, basicamente, é chegar e instalar a Next, Next, Next na maioria das vezes. Existem aí alguns pontos um pouco diferentes e nuances quando a gente está falando em rodar o Docker Desktop, por exemplo, no Windows.

**[03:17]** Então, merecem vídeos separados para a gente falar sobre isso. Fechou? Então, vamos nessa.

---

← [Docker Inc](../m02-introducao-e-primeiros-passos/f402-m02-a06-docker-inc.md) · [Instalando Docker no Windows com Luiz Carlos](../m02-introducao-e-primeiros-passos/f402-m02-a08-instalando-docker-no-windows-com-luiz-carlos.md) →
