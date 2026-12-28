---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 7
titulo: "Instalando o docker"
duracao: "04:22"
status: transcrita
conteudo_id: 8264
video_id: "80a2bff9-eec9-46b8-9bd7-7e1bce7185bc"
temas: []
---

# Instalando o docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Apresentação e configuração de ambiente](f330-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Configurando a IDE VScode](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a06-configurando-a-ide-vscode.md) · [Apresentação das features e introdução ao DDD com clean architecture](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a08-apresentacao-das-features-e-introducao-ao-ddd-com.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo a mais uma aula e nessa aula a gente vai instalar a última parte chave para ter o ambiente local funcionando corretamente. Então, que parte é essa? É o Docker, claro. Sem o Docker a gente não vai conseguir garantir uma homogeneidade em toda a nossa infraestrutura. A infraestrutura de produção, de homologação, ambiente local. O Docker ele consegue fazer com que a gente versione e crie uma infraestrutura como um código e torne tudo homogêneo. Então, a gente não vai ter mais aquela coisa de, ah, na minha máquina funciona. E agora vai ser tudo o mesmo ambiente igual. Eu vou ensinar aqui a forma mais simples que é instalar o Docker a partir do próprio instalador dele, mas eu recomendo que se você está utilizando principalmente um Windows, que você vá até o módulo aqui do FullCycle.

**[00:52]** O curso sobre como instalar o Docker e lá o Luiz dá um panorama geral de como instalar o Docker e como instalar o WSL2. Se você não sabe o que é isso, o WSL2 é basicamente um subsistema Linux dentro do Windows. Então, o Windows rodando todo o kernel do Linux para que seja muito mais amigável para os desenvolvedores. A gente sabe que o próprio Windows em si não é tão amigável assim com stacks que não é .NET, com stacks que não é o próprio Windows. E aí o subsistema Linux permitiu com que o Windows seja amplamente usado como um ambiente de trabalho para um desenvolvedor, beleza? Então, vamos lá. Dito isso, como é que eu faço para instalar o Docker no meu ambiente local? Então, eu venho aqui no Google e instalo o Docker MAC, no caso estou usando o MAC. Vou clicar aqui no primeiro carinha e aí já tem logo de cara aqui as duas opções. As duas opções para fazer o download do instalador. Mas aqui embaixo ele também comenta os requerimentos do sistema. Então, ele mostra aqui como instalar. Então, é basicamente fazer o download e mover o Docker app para dentro. Uma vez que você executa ele, depois você tem algumas configurações que você pode fazer. E também é possível instalar a partir da linha de comando. Mas eu acho que é besteira. A gente pode só fazer esses passos. Então, é basicamente clicar aqui. O seu download vai ser iniciado.

**[02:19]** Eu vou pausar o download, porque eu já tenho instalado. Mas uma vez que você terminar de instalar, você vai executar ele. Vai clicar dois cliques no instalador. Ele vai aparecer na janela. Você vai mover o app aqui para dentro de applications. E aí ele vai fazer todo o processo de instalação na sua máquina local e vai estar disponível para você utilizar. Uma vez que ele está disponível, você pode executar. E aí você vai ver essa carinha aqui. Então, já tem até algumas coisas sendo executadas aqui. Que a gente, no caso, não vai precisar. Mas é essa carinha que você vê. Quais as configurações eu utilizo? Então, aqui em resources, o meu Mac tem 12 cores. Eu deixo que o Docker utilize pelo menos uns 8. Pode ser que o ambiente local fique um pouco mais travado? Pode ser. Mas eu garanto que o Docker também está funcionando corretamente. Eu vou até diminuir. Vou deixar 6 cores aqui para o Docker.

**[03:15]** Memória, 8 gigas. Vou deixar 4. Eu acho que já é suficiente. Mais que o suficiente para o Docker estar funcionando bem. Swap de 3 gigas. Ok. E isso aqui é a parte de disco. O resto está tudo ok. Eu tenho aqui fileshare. Então, aqui são as pastas que eu deixo que o Docker faça um volume e tenha acesso. Aqui em processing eu não tenho nada. Network, ele configura qual subnet vai ser utilizada. Mas aqui é indiferente. Parte de kubernetes é indiferente. E funcionalidades experimentais, eu também não utilizo nada. Tá bom, galera? É essas configurações mesmo. E eu não gosto de deixar o Docker iniciando assim com o meu sistema. Justamente porque eu não uso o Docker sempre. Mas você fique à vontade para fazer isso. Ele, na verdade, está até em startup. Então, quando o Docker iniciar, ele abre esse dash. Mas não precisa. Eu vou tirar isso. E é isso. Apply and restart. E ele vai reiniciar o Docker. Mas a gente já está com tudo configurado. Combinado? Então, é isso.

**[04:20]** Muito obrigado!

---

← [Configurando a IDE VScode](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a06-configurando-a-ide-vscode.md) · [Apresentação das features e introdução ao DDD com clean architecture](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a08-apresentacao-das-features-e-introducao-ao-ddd-com.md) →
