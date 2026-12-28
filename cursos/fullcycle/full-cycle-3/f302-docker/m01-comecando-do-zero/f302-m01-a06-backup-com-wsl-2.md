---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Começando do zero"
aula: 6
titulo: "Backup com WSL 2"
duracao: "09:26"
status: transcrita
conteudo_id: 6714
video_id: "7680990e-c09c-4101-acee-7ded888860c5"
temas: []
---

# Backup com WSL 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Começando do zero](f302-m01-comecando-do-zero.md)

← [Dica WSL2 + systemd](../m01-comecando-do-zero/f302-m01-a05-dica-wsl2-systemd.md) · [Integrando Docker com WSL 2](../m01-comecando-do-zero/f302-m01-a07-integrando-docker-com-wsl-2.md) →

## Transcrição

**[00:00]** Salve, Deves! Beleza? Agora que a gente já instalou o WSL2, já sabe alguns truques básicos, a gente já consegue ir evoluindo com essa ferramenta. Vamos falar agora de um ponto bem delicado, e quando eu falo delicado é porque os alunos, as pessoas que assistem o nosso canal, que entram em contato com a gente, falam sobre essa situação do WSL2. Ah, mas você está falando comigo que eu tenho que pegar os meus projetos e colocar lá dentro do Linux, ou seja, dentro ali do barra home, que é onde a gente vai desenvolver. Mas como é que eu vou fazer backup disso? Eu estava acostumado a desenvolver os meus projetos no D2. Nos backups eu tenho o Google Drive instalado, Dropbox, etc.

**[00:46]** Vai complicar a minha vida ali. E como é que vai acontecer? Se eu formatar a minha máquina, eu perco o meu WSL2, como é que eu faço para manter ele? Aí a pessoa, com essas dúvidas, acaba ficando resistente. Não, porque eu já trabalho aqui com o meu D2. Eu não quero... Já começa com a situação que ela não quer pegar o projeto que está no C2. ou no D, e colocar dentro do Linux. Aí depois entra a questão de backup. Mas, até para mim, eu já vi uma forma que é bem simples de fazer o backup, e não imaginava que seria tão simples assim. Eu vou passar ela para vocês, e vocês vão ver que não tem esses preconceitos e essas barreiras, essas resistências, que vão impedir que você use o WSL2. Mas, lembrando, pessoal, lembrando, pegue os seus projetos que você vai usar com o WSL2 ali, e copie para dentro da barra home.

**[01:43]** Faça isso. Eu vou frisar isso durante várias aulas para vocês não esquecerem e para vocês perderem essa resistência. Você vai ganhar uma performance incrível que você não ganharia ali no barra mount e barra C. Então, vamos ver como fazer backup do WSL2. Vamos lá. Uma forma de fazer backup, se você quiser, a gente vai falar aqui de algumas, é você entrar na sua instância e copiar a pasta para o D2. Se você quer fazer dessa maneira, que não vai ser muito produtivo. Mas, lembrando, pessoal, hoje a gente tem Git tem GitHub, tem GitLab, tem Bitbucket, tem trocentas ferramentas para você mandar via Git o seu projeto ali, controlar a versão e fazer o backup dele.

**[02:32]** Então, de qualquer forma, independente se é WSL2 ou não, utilize Git para você poder fazer backup dos seus projetos. Se você não está utilizando, então repense dessa maneira. Outra situação que a gente pode fazer é se você tem o Google Drive instalado, o Dropbox instalado ou outra ferramenta que vai fazendo o backup, à medida que você vai modificando os seus arquivos, você pode apontar aqui para a rede. É como se fosse um outro computador numa rede, o WSL2. Apesar de ele estar dentro da sua máquina, o IP aqui eu poderia acessar outra máquina e eu consigo fazer o backup utilizando também o Google Drive e Dropbox. Mas eu não quero que vocês façam dessa forma.

**[03:19]** A gente pode fazer de uma forma mais produtiva ou descobrir isso. E é muito mais fácil até que a gente faça o backup não só dos nossos projetos, mas a gente faz o backup do Linux inteiro. Então, como funciona, na verdade, o WSL2? Não tem nenhuma mágica. É uma máquina virtual Linux, mais focada em performance com toda a tecnologia da Microsoft, mas é uma máquina virtual. Tem um segredo. Então, eu vou acessar aqui o AppData, então, eu coloco %% AppData. Vou acessar, em vez do roaming, local. E nós temos aqui a pasta Packages, onde principalmente os apps hoje do Windows 10, eles estão instalados aqui.

**[04:05]** Então, a gente pode ver Skype, o Windows Terminal também está aqui. E está aqui o nosso WSL2 da Canonical. A instalação toda está aqui. Se a gente for em local state, olha só o que a gente tem aqui. Nós temos um VHDX, que é uma extensão de máquina virtual. Olha o tamanho aqui dessa máquina virtual. 41.6 gigas. Eu tenho muita coisa aqui. Vários projetos, vários programas instalados dentro do meu Linux. Então, se eu copiar isso aqui para qualquer outro lugar que seja, eu formato o meu Windows e jogo aqui de novo, funciona.

**[04:51]** Simples assim. Você copiou o seu Linux inteiro. Vai chegar o ponto que você formata a sua máquina e já tem o WSL2 com tudo instalado. Não tem que fazer mais nada. Não é instalar do zero. Você não está copiando somente os seus projetos. Então, isso é muito legal. Inclusive, se você tiver aí um Dual Boot, ou até tiver uma outra máquina Linux e você quer acessar o que está aqui dentro, você pode montar... É um arquivo de máquina virtual comum. Você monta ele lá no seu Ubuntu, no seu Mint. Acessa todos os seus arquivos que estão aqui dentro do WSL2, na verdade, aqui. Lá no seu Linux. Então, isso é possível porque é apenas uma máquina virtual.

**[05:38]** Mas como funciona o processo de você reposicionar isso aqui? Então, você copiou para algum lugar. Aí, você vai chegar lá na sua máquina que você acabou de formatar. Digita lá o Ubuntu. Aquele Ubuntu que eu recomendei para vocês. Você vai fazer a instalação dele e faz o início pela primeira vez. Então, ele vai perguntar ali qual é o nome do usuário. Coloque o mesmo usuário que está lá na sua instância ali do seu arquivo de máquina virtual. E coloque a mesma senha para não ter nenhum conflito. Então, ele vai iniciar zerado. Então, você vai no seu PowerShell. Não precisa ser em modo administrador, não.

**[06:25]** Faz um shutdown. Pronto. Matou o Ubuntu que está rodando ali porque ele precisa desligar para você sobrescrever. Então, você vai e copia nesse caminho de pasta aqui o seu DHDX. Então, é só você abrir novamente o WSL e já vai estar tudo pronto. Então, vocês viram como é fácil que não tem mais resistência? Então, lembrando, coloque os seus projetos aqui. Não coloque dentro de //mnt//c. Não estou falando para vocês deixarem de utilizar os seus C2 pontos, tá? Eu faço várias execuções do //mnt//c. Mas são coisas pontuais. Meu desenvolvimento hoje todo é dentro do Linux e o backup.

**[07:13]** Eu só copio. Um HD. Que é esse HD externo aqui, ó. Copio para lá os meus 40 GB. Eu tenho 2 TB aqui e pronto. Na verdade, depois do WSL 2 minha vida ficou bem mais fácil porque quando eu preciso formatar o meu Windows por alguma necessidade a gente sabe que sempre acontece algum problema. Eu já tenho tanta pouca coisa no Windows. Tem ali música, fotos, coisa bem fácil de fazer backup, que eu já tenho o backup disso. Eu nem tenho medo mais de perder os meus projetos, porque basicamente está tudo dentro do Linux e está tudo ali dentro daquele arquivinho fechado. Como se eu tivesse compactado tudo. Então, formato tranquilamente, habilito ali de volta e já estou pronto para programar.

**[08:01]** E agora com isso você formata em algumas horas, você já está com tudo configurado. Até mesmo depois a gente vai ver com Docker. Então não tem aquela dificuldade, você instala PHP, instala Python, instala Ruby, instala um monte de coisa. Como você já está copiando o WSL 2 que você já estava utilizando antes, já está tudo consolidado. Já tem que instalar o que for necessário no Windows. Então pessoal, acho que eu quebrei uma grande resistência de muita gente. Tranquilo. Comece a utilizar o WSL 2, como eu falei, se você nunca utilizou o Linux. Vai ser uma nova trilha que você vai caminhar. Você vai passar por algumas dificuldades, a adaptação não é fácil. A gente está na zona de conforto, mas para você que já tem mais experiência, essa questão do backup e a resistência, tá aí uma forma bem simples de você backupar todo o seu sistema.

**[08:54]** Então não tem desculpa. Então lembre-se, mas vou lembrar disso mais uma vez, coloque seus projetos dentro do Linux para você ter performance e não no barra mount barra C. Então agora a gente vai só configurar o Docker, para consolidar tudo isso. Mas agora nós temos esse ambiente incrível que quebrou esse paradigma no sistema para instalar o Windows. É isso aí e até a próxima.

---

← [Dica WSL2 + systemd](../m01-comecando-do-zero/f302-m01-a05-dica-wsl2-systemd.md) · [Integrando Docker com WSL 2](../m01-comecando-do-zero/f302-m01-a07-integrando-docker-com-wsl-2.md) →
