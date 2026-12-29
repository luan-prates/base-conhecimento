---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Redes e Máquinas Virtuais"
aula: 5
titulo: "Máquinas Virtuais - Prática"
duracao: "12:00"
status: transcrita
conteudo_id: 1117
video_id: "07bdba30-ca74-408e-a5fd-20b2234c741e"
temas: []
---

# Máquinas Virtuais - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Redes e Máquinas Virtuais](dp17-m02-redes-e-maquinas-virtuais.md)

← [Máquinas Virtuais - Introdução](../m02-redes-e-maquinas-virtuais/dp17-m02-a04-maquinas-virtuais-introducao.md) · [Security Group](../m02-redes-e-maquinas-virtuais/dp17-m02-a06-security-group.md) →

## Transcrição

**[00:00]** Show de bola! Então vamos aqui começar a criar a nossa máquina virtual. Eu vou voltar aqui para a minha tela e eu vou continuar aqui o projeto. Como eu já tenho aqui a minha subnet, eu vou inserir a minha máquina virtual nessa subnet. Mas antes de colocar e criar a minha máquina virtual, eu preciso criar a minha interface de rede a minha Network interface que vai ser a placa de rede que eu vou espetar lá na minha máquina virtual para poder criar ela e vincular ela na rede então eu já vou criar aqui e como eu preciso acessar essa minha rede ou melhor essa minha máquina virtual de forma pública acessar aqui minha rede, ou melhor, essa minha máquina virtual de forma pública, acessar aqui do meu ambiente para poder acessar remotamente, eu vou criar também um IP público e vou vincular a essa placa de rede, a essa network interface.

**[00:58]** Então, primeiro passo, criar um IP público. Então, vamos lá. Eu vou entrar aqui na documentação do meu provider do Terraform e vou procurar aqui, ó, public IP. Certo? E aí eu tenho aqui, ó, public IP. E aí eu vou criar esse meu IP público. No caso aqui está em DataSource, eu vou vir aqui em Resource e aí eu vou criar esse IP público. Então vem aqui, vou colocar aqui esse meu IP. E aí eu vou colocar aqui, aula public IP. E aí eu vou definir aqui o meu nome, vai ser aula public IP, dessa forma aqui, ok?

**[01:51]** Vou definir aqui o resource group name, que vai ser o meu resource group, aqui a localização é a mesma coisa, vou definir aqui o método de alocação como estático poderia ter aqui a tag como em qualquer outro resource poderia ter aqui vou até botar aqui environment aula poderia colocar inclusive aqui nos meus outros recursos também vou te colocar aqui ó vou botar aqui no meu resource group vou colocar aqui na minha Vnet e por aí vai, certo? Vou deixar aqui o environment aula. E beleza, então agora que eu defini aqui o meu IP público, eu vou definir o network interface.

**[02:36]** Então eu venho aqui, certo? Network interface. E aí eu vou procurar aqui ó Network interface e aí eu vou ter aqui ó a Network interface para poder declarar aqui para depois utilizar na minha máquina virtual então vou colocar aqui também mesma coisa você vê que é importante utilizar a documentação para você ter essa referência da documentação. A documentação vai sempre te ajudar aqui na hora de você criar os seus recursos. Então, eu vou colocar ele aqui, o meu resource, ou melhor, o meu network interface. Vou definir aqui o nome como aula, opa, vou botar aqui, aula underscore nick, certo?

**[03:29]** E vou definir aqui, aula nick, e vou utilizar aqui o resource group, beleza? Vou botar aqui também, ah, no caso aqui, eu vou definir a minha subnet, em qual subnet que eu vou vincular essa interface de rede porque ela vai ter um ip da minha subnet e depois aqui no caso eu vou deixar dessa forma aqui ok tá tudo certo botar aqui o nome como vou botar aqui o name como aula certo subnet aí de e eu vou definir aqui também na no caso aqui eu definir o meu IP privado não IP privado dessa minha interface de rede e agora também eu preciso definir o IP público que tá aqui nesse IP público que eu acabei de alocar então vou botar aqui ó é rm public IP aula. Aide certo vinculei aqui beleza criei aqui a minha interface de rede agora eu vou criar a minha máquina virtual.

**[04:45]** Beleza? E para conseguir aqui criar a minha máquina virtual, primeiro eu preciso definir qual vai ser o sistema operacional que eu vou utilizar. Por que isso? Se eu vir aqui, Virtual Machine, você vê que eu tenho aqui o Linux Virtual Machine e eu tenho aqui também o Windows Virtual Machine Ah Fabrício, mas tem aqui o Virtual Machine, certo? Mas a própria documentação Ela sugere para você utilizar aqui A máquina virtual já com um recurso Com um sistema operacional que você vai utilizar Então no caso aqui eu vou colocar Deixa eu botar aqui o meu bloco, deixa eu voltar lá na documentação, eu vou utilizar aqui o Linux Virtual Machine, certo?

**[05:34]** E aí, eu já tenho aqui a estrutura inicial, certo? Aqui, Virtual Machine, posso pegar esse bloco aqui e utilizar esse próprio carinha aqui certo? aqui no caso eu vou botar aula virtual machine, vou definir aqui aula traço vm, defino aqui o meu resource group, meu resource group, aqui no caso eu preciso vincular a interface de rede, que eu acabei de criar, eu posso ter mais de uma interface de rede, como você pode ver aqui, eu vou definir aqui o nome de usuário, o username que eu vou utilizar para autenticar e eu preciso também vincular uma chave SSH, uma chave pública que eu vou utilizar aqui para poder acessar via SSH, então eu vou adicionar a chave pública e preciso ter também a chave privada, no meu caso eu tenho aqui, se eu executar aqui um ls, aqui direto, meu diretório ssh, opa, faz certo que dá certo, né? Se eu botar aqui, ó, eu tenho, opa, o que que aconteceu aqui? Não consigo acessar esse diretório. Ah, putz, faz certo, dá certo, né?

**[07:05]** Faltou o ponto aqui. Olha lá, eu tenho várias chaves. No caso aqui, eu vou utilizar a ID RSA e a ID RSA Pub. No caso, já está até aqui. Beleza? Então, beleza. Vou definir aqui. Já está definida aqui a chave. Aqui eu tenho o disco. Eu não vou alterar. Eu tenho aqui a imagem que eu vou utilizar No caso eu vou utilizar aqui realmente o Ubuntu 22.04, então não vou alterar E aqui eu poderia mudar o perfil computacional, certo? Poderia colocar aqui outro perfil computacional Você pode testar outros perfis computacionais sem problema nenhum Eu vou deixar esse aqui mesmo O username, mesma coisa aqui. O admin, username. Estou definindo o usuário admin aqui. Beleza?

**[07:51]** Aqui também. E aí, Fabrício, é só isso. É só isso. Tão simples quanto isso. Se eu vir aqui agora, vou executar aqui, terraform, apply. Vamos ver o que vai acontecer. ele vai mostrar aqui o meu plano de execução e aí Opa deu um erro aqui vamos ver a vai ser aqui dá certo né Eu provavelmente não alterei Cadê eu não alterei aqui em algum lugar esse exemplo deixa eu ver aqui interface example não foi declarado, ué, mas eu não alterei ah, não salvei aqui o arquivo, né faz certo que dá certo, vamos lá executo de novo, ele vai fazer aqui o apply e aí vamos ver o que que vai rolar terraform apply beleza, ó executou, vou entrar aqui, dá um yes, e aí ele vai criar aqui pra mim a minha máquina virtual esse processo aí vai demorar um pouquinho porque ele vai alterar aqui os meus recursos, eu vou cortar aqui pro momento que ele termina pra gente ver o resultado, bom aqui ó ele terminou de fazer a criação da minha máquina virtual.

**[09:06]** Então vamos lá no painel ver como é que ficou. Então eu vou vir aqui no painel do Azure e vou atualizar aqui. Deixa eu vir aqui no filtro. Ah, tá aqui. Vamos vir aqui no filtro. Eu tenho aqui os meus recursos, inclusive a máquina virtual. Então, aqui ele mostra para mim a máquina virtual e ele me dá aqui o endereço IP, ele me dá aqui o perfil computacional da minha máquina. Eu tenho aqui todas as informações da minha máquina virtual assim como eu criei aqui inclusive eu posso fazer o seguinte pra pegar aqui essa esse ip público para poder acessar eu posso adicionar aqui na um output na para ir retornar pra mim o ip assim que terminar de executar aqui o projeto então vou botar aqui public IP beleza definir aqui o value como rm e aí eu vou pegar aqui o public ip.ipaddress.

**[10:27]** E aí eu executo aqui de novo. Terraform apply. Ou então eu venho aqui já na terraform output. Executo. Ele vai mostrar aqui para mim o output. Vamos ver aqui. Beleza. Ah, tem que executar aqui o o apoi pra ele pegar pra mim o output então vamos lá daqui um apoi beleza e as é isso vai me dar aqui e aí depois aqui vai funcionar agora e funciona e eu posso acessar aqui a minha máquina SSH admin user colocar aqui o IP e aí executa aqui ele vai acessar a minha máquina só que olha só ele não tá acessando a minha máquina porque porque eu criei aqui a minha máquina só que eu não coloquei as regras para poder acessar a minha máquina virtual aí vai ficar tentando acessar só que o acesso ele está bloqueado então agora eu preciso adicionar o security group o grupo de segurança aqui pra mim pra minha máquina virtual para poder liberar o acesso mas isso a gente vai fazer no próximo vídeo

---

← [Máquinas Virtuais - Introdução](../m02-redes-e-maquinas-virtuais/dp17-m02-a04-maquinas-virtuais-introducao.md) · [Security Group](../m02-redes-e-maquinas-virtuais/dp17-m02-a06-security-group.md) →
