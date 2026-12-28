---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Comandos e Conceitos Intermediários do Linux"
aula: 3
titulo: "Comando SUDO"
duracao: "06:28"
status: transcrita
conteudo_id: 64643
video_id: "f0d53328-72e3-40a3-b314-9f9ae70e8751"
temas: []
---

# Comando SUDO

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Comandos e Conceitos Intermediários do Linux](da16-m03-comandos-e-conceitos-intermediarios-do.md)

← [Link Simbólico](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a02-link-simbolico.md) · [Comandos CHOWN e CHMOD](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a04-comandos-chown-e-chmod.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente ao nosso curso de Linux e agora vamos falar do comando sudo. Pessoal, esse comando aqui é um comando que você vai ter que ter mais atenção, porque o comando sudo é um comando que é um comando administrativo. Ou seja, existe a possibilidade de você modificar muitas coisas do seu sistema, inclusive deixá-lo inoperante. Então, todos os comandos que você fizer com sudo, você tem que prestar um pouco mais de atenção, porque você não vai modificar a sua coisa na sua pasta de usuário. Mas não precisa de pânico, porque você está na máquina virtual, não está na sua máquina principal e a máquina virtual você sempre pode reinstalá-la ou então você pode criar um snapshot dela, que é um ponto de partida onde você pode continuar de lá. Ok, então vamos lá. O que é esse comando sudo? É um comando que você utiliza para te dar privilégio de super usuário ou privilégio administrativo para que você execute outros comandos.

**[00:51]** Por exemplo, eu tenho privilégios com o meu usuário Daniel, vou botar aqui quem sou eu, o comando whoami, o seu usuário Daniel. Quais são os meus grupos? Esses são os meus grupos. E dentro dos meus grupos tem o grupo adm e tem o grupo sudo. Esses grupos, eles vão nos dar permissão de super usuário quando a gente executar o comando sudo. Esse comando sudo que a gente vai executar já já, ele tem um arquivo de configuração que a gente tem que atentar um pouco. O arquivo de configuração é barretseta barra sudoers e eu vou botar aqui o conteúdo desse arquivo usando o comando cat. Aí ele está me dizendo que eu não tenho permissões, porque esse arquivo é um arquivo muito importante de configuração que dá privilégios administrativos, então ele não vai deixar para qualquer usuário, somente para usuários que tenham privilégio administrativo.

**[01:44]** Então eu vou elevar o meu privilégio agora, como administrador, antes do comando cat, eu vou botar o comando sudo. Então ele está dizendo que eu vou fazer isso aqui como super usuário, como se fosse super usuário faz. Do em inglês é fazer, o verbo fazer, e su é super usuário, o administrador, super usuário faz, faz o que? O cat etc sudoers, e quando eu faço isso ele pede uma senha, a minha senha, e aí está aqui o conteúdo do arquivo. A parte importante do conteúdo do arquivo é o seguinte, ele está dizendo que tanto quem está no grupo administrativo, admin, como quem está no grupo sudo, eles têm permissões para fazer tudo, isso aqui que significa basicamente permissão para fazer tudo. Tem algumas nuances aqui de configuração, mas basicamente os dois aqui estão dizendo que pode fazer tudo.

**[02:33]** E outro usuário que pode fazer tudo é o root, que é o nome do super usuário do Linux, do maior administrador do Linux. Então se você está dentro do grupo sudo, você tem as mesmas permissões dele, e o grupo administrativo também tem as mesmas permissões. Tem algumas diferenças aqui poucas, mas eu não vou discuti-las agora, depois eu olho no manual do sudo, que eu vou depois explicar para você como consultar o manual e você vê essas pequenas diferenças. Ok, o que é que eu posso fazer com isso? O que é que eu posso fazer com o sudo? Por exemplo, se eu tentar criar um arquivo lá em barra, opa, eu botei fld em vez de ls, lá em barra eu não vou ter permissão, por quê? Porque tudo aqui em barra, no diretório raiz, tudo pertence a root, tudo pertence ao administrador principal. Então, por exemplo, se eu fizer touch para criar um arquivo barra meu arquivo, ele vai dizer que a permissão é negada. Então, se por um acaso eu precisasse criar esse arquivo aqui dentro de barra, eu teria que ser super usuário, então eu vou lá sudo touch meu arquivo e eu criei esse arquivo.

**[03:41]** Se eu agora botar ls-l, aparece aqui meu arquivo, e ele está como se fosse o administrador que tivesse criado, e não como se fosse o Daniel, então eu elevo o privilégio, eu faço comandos como se fosse o super usuário. Bom, um exemplo bom, porque eu criei um arquivo, eu vou removê-lo, porque eu não quero ficar sujando o sistema com arquivos na parte principal, na parte raiz. Eu vou remover meu arquivo, barra meu arquivo, ele removeu, ok, nenhum problema. Cuidado com o que você for remover aqui, porque você vai desconfigurar o sistema todo. Mas para que é mais interessante usar o sudo? Para executar alguns comandos como mudar a permissão de usuários, por exemplo, você é Daniel, mas você quer mudar as permissões de João, ou então dar permissão ao João alguma coisa específica, então só o super usuário pode fazer isso, então você eleva o privilégio.

**[04:37]** Você quer configurar algum serviço específico, por exemplo, na pasta barra etc, é uma pasta que tem configuração de várias coisas, várias coisas no seu sistema. Por exemplo, se você quisesse configurar alguma coisa relacionada aos IPs da sua rede, tem um arquivo chamado hosts, que você pode querer configurar esse arquivo. Então você teria que usar o sudo, por exemplo, chamar um editor que já vem com o Linux. Eu não vou ensinar você a usar esse editor, eu vou usar aqui, mas eu não vou ensinar você a usar ele, porque eu vou ensinar a usar um editor melhor do que ele. O Nano L é bom, mas ele não é um editor muito moderno e é mais difícil de usar do que o que eu vou ensinar mais na frente. Mas eu vou abrir aqui, aí tem o arquivo hosts que está dizendo que o meu host local, o IP dele é esse.

**[05:29]** Então se eu quisesse mudar o IP de algum host da minha rede, por exemplo, se eu tivesse uma impressora e eu quisesse botar aqui impressora, tentar o IP, eu mudaria esse arquivo. Só que esse arquivo é um arquivo que não pertence a Daniel, pertence ao super usuário. Então, por exemplo, eu vou sair aqui e vou lhe mostrar que esse arquivo pertence ao super usuário. Então eu não posso editar esse arquivo, a não ser que use o sudo. Se eu usar o sudo, eu posso editar esse arquivo com o comando nano ou outro editor qualquer. Então é para isso que serve o comando sudo, é levar privilégio, você se torna o super usuário, você se torna o administrador do sistema. Então ele vem com responsabilidades, grande poder, grandes responsabilidades. Então na próxima aula nós vamos ver como mudar permissões de arquivos de outros usuários, mudar quem vai ser o dono do arquivo.

**[06:22]** Então para isso a gente vai precisar do comando sudo. Então vamos lá, até a próxima aula.

---

← [Link Simbólico](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a02-link-simbolico.md) · [Comandos CHOWN e CHMOD](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a04-comandos-chown-e-chmod.md) →
