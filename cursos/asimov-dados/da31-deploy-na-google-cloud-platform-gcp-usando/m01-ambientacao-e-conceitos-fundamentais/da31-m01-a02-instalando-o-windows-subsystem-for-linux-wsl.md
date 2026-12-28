---
tipo: aula
curso: "Analista de Dados"
disciplina: "Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)"
modulo: "Ambientação e conceitos fundamentais"
aula: 2
titulo: "Instalando o Windows Subsystem for Linux (WSL)"
duracao: "05:00"
status: transcrita
conteudo_id: 1077
video_id: "525d5a33-e164-4c8a-aea1-bf75f5d66aa5"
temas: []
---

# Instalando o Windows Subsystem for Linux (WSL)

[Analista de Dados](../../00-analista-de-dados.md) › [Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)](../da31-deploy-na-google-cloud-platform-gcp-usando.md) › [Ambientação e conceitos fundamentais](da31-m01-ambientacao-e-conceitos-fundamentais.md)

← [Como será o processo de deploy na GCP](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a01-como-sera-o-processo-de-deploy-na-gcp.md) · [Clonando um projeto do GitHub para o WSL](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a03-clonando-um-projeto-do-github-para-o-wsl.md) →

Material: <https://drive.google.com/file/d/1y1iGIKKeObPYjzcp0dl61a-HWUZhqb2c/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, como a gente vai estar precisando utilizar o Linux para poder fazer o processo de deploy da nossa aplicação, e na verdade não é nem que a gente vai precisar utilizar, mas é uma opção, eu optei por a gente estar utilizando o Linux em vez de usar diretamente o Windows, porque se a gente fosse usar diretamente o Windows, a gente iria ter algumas restrições, algumas limitações que eu acredito que iriam estar deixando o nosso processo um pouco mais travado, que com o Linux eu acho que isso vai ser um pouco mais fluido. Então para a gente estar podendo utilizar o Linux dentro do Windows, a gente vai precisar instalar o WSL, que é o Windows Subsystem for Linux. O Linux a gente vai estar colocando ele, vai estar montando ele na verdade dentro do Windows para a gente poder contenerizar a nossa aplicação, poder utilizar o Docker de uma maneira mais próxima, de uma maneira mais adequada.

**[00:51]** E para a gente poder dar início, então é isso, o primeiro passo que a gente vai fazer é instalar o WSL, então eu vou mostrar para vocês aqui na minha tela, vou até botar aqui como instalar o WSL. Primeiro passo, a documentação oficial do WSL está aqui, vocês vão ver que é bem simples, vou até mostrar para vocês aqui, o que ele fala, a primeira coisa que ele fala é para a gente abrir o nosso PowerShell e digitar esse comando aqui, wsl //install, então eu vou abrir aqui o meu PowerShell, no meu menu iniciar, só digito Power e já vem aqui no PowerShell, ele abriu aqui do lado, e aí o que eu vou fazer, eu vou só dar um botão direito aqui e ele copia e ENTER, aí ele vai me pedir a permissão aqui, eu vou dar um sim, e agora ele vai começar a instalação, e aí assim que terminar a instalação a gente volta aqui, ele apareceu aqui, vocês podem clicar em sim, e ele vai estar continuando aqui instalando, e enquanto eu instalo aqui, na verdade pessoal, eu queria falar com vocês que o Linux é um sistema operacional que possui algumas distribuições, o que seria essas distribuições?

**[01:58]** São ambientes que utilizam a mesma lógica, o mesmo ambiente do Linux, mas eles têm algumas coisas diferentes entre si, por default o processo de instalação do WSL dessa maneira que a gente fez aqui, botando wsl //install, ele vai instalar o Ubuntu, que é uma das distribuições mais conhecidas, talvez até a mais conhecida do Linux, que ele até fala aqui, esse comando abrir os recursos, instalar distribuição Ubuntu do Linux, essa distribuição é por padrão escolhida, mas eventualmente se vocês conhecerem alguma outra distribuição e tiverem preferência, vocês podem fazer a instalação nesse formato aqui, wsl //install, aí bota um traço D e escreve aqui do lado o nome da distribuição que vocês quiserem, se quiserem usarem aí o Elementary, o Mint, ou algum outro, vocês podem estar utilizando, mas a gente vai estar utilizando aqui por default o Ubuntu, e aí aqui vocês podem ver a mensagem dizendo o êxito na operação, então a gente conseguiu instalar o nosso WSL, e aí até aqui quando eu digito também o WSL vocês podem ver que ele pede para eu reiniciar o sistema, então é isso que eu vou estar fazendo aqui, eu vou parar a gravação rapidinho, porque eu estou fazendo esse processo pela primeira vez aqui nessa máquina com vocês, então ele não tinha o WSL, então por conta disso eu vou precisar reiniciar aqui, e aí na volta, que eu vou voltar dessa parte aqui, a partir da reinicialização aqui da minha máquina, então até mais.

**[03:15]** Então voltando aqui pessoal, vocês podem já estar vendo aqui que na minha tela, assim que eu reiniciei minha máquina, já abriu essa janela ali do meu prompt, dizendo que está instalando, ele está instalando o Ubuntu, lembrem que eu falei antes que por default a gente utilizando aquele comando de instalar o WSL, por default ele ia instalar o Ubuntu, que é a distribuição do Linux que está sendo instalada aqui agora, então vamos aguardar terminar aqui, e aí assim que acabar a sequência a gente continua. Depois de alguns minutinhos do processo de instalação, aparece essa mensagem aqui, para a gente colocar o username, ou seja, a gente vai colocar o nome de usuário para essa nossa máquina que vai ser montada no Windows, então no meu caso aqui eu vou colocar Mateus Asimov, aí provavelmente ele vai me pedir uma senha também, vamos ver, pedi uma senha aqui, aí vocês colocam aí uma senha, digita novamente a senha, beleza, instalação sucesso, concluída, vamos esperar ele finalizar o processo, e aí feito, agora a gente já está dentro do nosso Linux, do nosso sistema, da nossa máquina virtual do Linux que está montada aí no nosso sistema Windows, então é isso pessoal, essa é a aula, a gente instalou o WSL como vocês viram, e aí nas próximas aulas a gente vai estar fazendo tudo a partir do WSL, todo o ambiente vai abrir a partir do Ubuntu, que é a distribuição do Linux que a gente vai estar utilizando, e nela que vai estar a nossa aplicação que a gente vai subir, que vai containerizar ela para dar o deploy para o meio do Docker, lá para Google Cloud, usando o Cloud Run, então até a próxima aula.

---

← [Como será o processo de deploy na GCP](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a01-como-sera-o-processo-de-deploy-na-gcp.md) · [Clonando um projeto do GitHub para o WSL](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a03-clonando-um-projeto-do-github-para-o-wsl.md) →
